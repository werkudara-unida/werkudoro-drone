#include "drone_plugins/physics_plugin.hpp"

#include <gz/common/Console.hh>
#include <gz/math/Vector3.hh>
#include <gz/sim/Link.hh>
#include <gz/sim/Model.hh>
#include <gz/sim/Util.hh>

namespace drone_plugins
{

void PhysicsPlugin::Configure(
  const gz::sim::Entity & _entity,
  const std::shared_ptr<const sdf::Element> & _sdf,
  gz::sim::EntityComponentManager & _ecm,
  gz::sim::EventManager & _eventMgr)
{
  drone_entity_ = _entity;

  if (_sdf->HasElement("drag_linear")) {
    drag_linear_ = _sdf->Get<double>("drag_linear");
  }
  if (_sdf->HasElement("drag_angular")) {
    drag_angular_ = _sdf->Get<double>("drag_angular");
  }
  if (_sdf->HasElement("ground_effect")) {
    ground_effect_enabled_ = _sdf->Get<bool>("ground_effect");
  }
  if (_sdf->HasElement("ground_effect_h0")) {
    ground_effect_h0_ = _sdf->Get<double>("ground_effect_h0");
  }

  gzmsg << "PhysicsPlugin configured for entity " << _entity << std::endl;
}

void PhysicsPlugin::PreUpdate(
  const gz::sim::UpdateInfo & _info,
  gz::sim::EntityComponentManager & _ecm)
{
  gz::sim::Model model(drone_entity_);
  auto link = model.LinkByName(_ecm, "base_link");
  if (link == gz::sim::kNullEntity) {return;}

  // Get current state
  auto pos = gz::sim::worldPose(_ecm, link);
  auto vel = gz::sim::getComponentData<gz::sim::components::LinearVelocity>(_ecm, link);
  auto ang_vel = gz::sim::getComponentData<gz::sim::components::AngularVelocity>(_ecm, link);

  if (!vel || !ang_vel) {return;}

  // === Aerodynamic drag ===
  // F_drag = -drag_coeff * |v| * v  (quadratic drag)
  gz::math::Vector3d v = gz::math::Vector3d(vel->X(), vel->Y(), vel->Z());
  double speed = v.Length();
  if (speed > 0.001) {
    gz::math::Vector3d drag_force = -drag_linear_ * speed * v;

    gz::sim::math::Vector3d force(drag_force.X(), drag_force.Y(), drag_force.Z());
    gz::sim::addForce(_ecm, link, force);
  }

  // === Angular drag ===
  // Torque_angular = -drag_angular * omega
  gz::math::Vector3d omega = gz::math::Vector3d(ang_vel->X(), ang_vel->Y(), ang_vel->Z());
  if (omega.Length() > 0.001) {
    gz::math::Vector3d angular_drag = -drag_angular_ * omega;

    gz::sim::math::Vector3d torque(angular_drag.X(), angular_drag.Y(), angular_drag.Z());
    gz::sim::addTorque(_ecm, link, torque);
  }

  // === Ground effect (optional) ===
  // Thrust increases when close to ground: factor = h / (h + h0)
  if (ground_effect_enabled_ && pos) {
    double height = pos->Pos().Z();
    if (height < ground_effect_h0_ * 3 && height > 0.01) {
      double factor = height / (height + ground_effect_h0_);
      // This modifies the gravity compensation, not applied directly here
      // The motor plugin should account for this
      (void)factor;  // placeholder for future integration
    }
  }
}

}  // namespace drone_plugins

GZ_ADD_PLUGIN(drone_plugins::PhysicsPlugin,
  gz::sim::System,
  drone_plugins::PhysicsPlugin::ISystemConfigure,
  drone_plugins::PhysicsPlugin::ISystemPreUpdate)
