#include "drone_plugins/motor_plugin.hpp"

#include <gz/common/Console.hh>
#include <gz/math/Vector3.hh>
#include <gz/sim/Model.hh>
#include <gz/sim/Util.hh>

namespace drone_plugins
{

void MotorPlugin::Configure(
  const gz::sim::Entity & _entity,
  const std::shared_ptr<const sdf::Element> & _sdf,
  gz::sim::EntityComponentManager & _ecm,
  gz::sim::EventManager & _eventMgr)
{
  drone_entity_ = _entity;

  // Read parameters from SDF
  if (_sdf->HasElement("thrust_coeff")) {
    thrust_coeff_ = _sdf->Get<double>("thrust_coeff");
  }
  if (_sdf->HasElement("torque_coeff")) {
    torque_coeff_ = _sdf->Get<double>("torque_coeff");
  }

  // Motor positions (default X configuration)
  double arm = _sdf->HasElement("arm_length") ? _sdf->Get<double>("arm_length") : 0.25;
  double d = arm * 0.7071;  // arm * cos(45deg)
  motor_positions_ = {{
    {d, -d, 0.0},    // FL
    {d,  d, 0.0},    // FR
    {-d,  d, 0.0},   // RR
    {-d, -d, 0.0}    // RL
  }};

  // Setup ROS 2 node
  if (!rclcpp::ok()) {
    rclcpp::init(0, nullptr);
  }
  ros_node_ = std::make_shared<rclcpp::Node>("motor_plugin");

  motor_sub_ = ros_node_->create_subscription<drone_interfaces::msg::MotorCommand>(
    "motor_command", 10,
    std::bind(&MotorPlugin::OnMotorCommand, this, std::placeholders::_1));

  gzmsg << "MotorPlugin configured for entity " << _entity << std::endl;
}

void MotorPlugin::OnMotorCommand(const drone_interfaces::msg::MotorCommand::SharedPtr msg)
{
  motor_rpm_[0] = msg->motor0_rpm;
  motor_rpm_[1] = msg->motor1_rpm;
  motor_rpm_[2] = msg->motor2_rpm;
  motor_rpm_[3] = msg->motor3_rpm;
}

void MotorPlugin::PreUpdate(
  const gz::sim::UpdateInfo & _info,
  gz::sim::EntityComponentManager & _ecm)
{
  // Spin ROS node
  rclcpp::spin_some(ros_node_);

  gz::math::Vector3d total_force{0, 0, 0};
  gz::math::Vector3d total_torque{0, 0, 0};

  for (int i = 0; i < 4; ++i) {
    double rpm = motor_rpm_[i];
    if (rpm <= 0) {continue;}

    // Thrust = k_t * omega^2 (omega = rpm * 2*pi/60)
    double omega = rpm * 0.10472;  // 2*pi/60
    double thrust = thrust_coeff_ * omega * omega;

    // Torque reaction = k_q * omega^2 (opposite to rotation direction)
    double torque_reaction = torque_coeff_ * omega * omega * motor_directions_[i];

    // Apply thrust upward (Z axis in body frame)
    total_force += gz::math::Vector3d(0, 0, thrust);

    // Apply torque reaction around Z axis
    total_torque += gz::math::Vector3d(0, 0, torque_reaction);

    // Rotor drag torque (opposes rotation)
    total_torque += gz::math::Vector3d(0, 0, -torque_reaction * 0.1);
  }

  // Apply force at center of mass
  gz::sim::math::Vector3d force(total_force.X(), total_force.Y(), total_force.Z());
  gz::sim::math::Vector3d torque(total_torque.X(), total_torque.Y(), total_torque.Z());

  // Set forces on the link
  gz::sim::Model model(drone_entity_);
  auto link = model.LinkByName(_ecm, "base_link");
  if (link != gz::sim::kNullEntity) {
    gz::sim::setForce(_ecm, link, force);
    gz::sim::setTorque(_ecm, link, torque);
  }
}

}  // namespace drone_plugins

GZ_ADD_PLUGIN(drone_plugins::MotorPlugin,
  gz::sim::System,
  drone_plugins::MotorPlugin::ISystemConfigure,
  drone_plugins::MotorPlugin::ISystemPreUpdate)
