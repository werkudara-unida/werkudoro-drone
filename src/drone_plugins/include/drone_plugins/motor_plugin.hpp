#ifndef DRONE_PLUGINS__MOTOR_PLUGIN_HPP_
#define DRONE_PLUGINS__MOTOR_PLUGIN_HPP_

#include <gz/sim/System.hh>
#include <gz/transport/Node.hh>
#include <rclcpp/rclcpp.hpp>
#include <drone_interfaces/msg/motor_command.hpp>

namespace drone_plugins
{

class MotorPlugin
  : public gz::sim::System,
    public gz::sim::ISystemConfigure,
    public gz::sim::ISystemPreUpdate
{
public:
  void Configure(
    const gz::sim::Entity & _entity,
    const std::shared_ptr<const sdf::Element> & _sdf,
    gz::sim::EntityComponentManager & _ecm,
    gz::sim::EventManager & _eventMgr) override;

  void PreUpdate(
    const gz::sim::UpdateInfo & _info,
    gz::sim::EntityComponentManager & _ecm) override;

private:
  void OnMotorCommand(const drone_interfaces::msg::MotorCommand::SharedPtr msg);

  gz::sim::Entity drone_entity_{gz::sim::kNullEntity};
  gz::transport::Node node_;

  // Motor positions relative to CG (x, y, z)
  std::array<math::Vector3d, 4> motor_positions_;
  // Motor directions: 1=CW, -1=CCW
  std::array<int, 4> motor_directions_{1, -1, 1, -1};

  // Physical parameters
  double thrust_coeff_{1.5e-5};
  double torque_coeff_{2.0e-7};

  // Current RPM
  std::array<double, 4> motor_rpm_{0, 0, 0, 0};

  // ROS 2
  std::shared_ptr<rclcpp::Node> ros_node_;
  rclcpp::Subscription<drone_interfaces::msg::MotorCommand>::SharedPtr motor_sub_;
};

}  // namespace drone_plugins

#endif  // DRONE_PLUGINS__MOTOR_PLUGIN_HPP_
