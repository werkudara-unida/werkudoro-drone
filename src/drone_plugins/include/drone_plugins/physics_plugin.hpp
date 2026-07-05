#ifndef DRONE_PLUGINS__PHYSICS_PLUGIN_HPP_
#define DRONE_PLUGINS__PHYSICS_PLUGIN_HPP_

#include <gz/sim/System.hh>
#include <gz/transport/Node.hh>

namespace drone_plugins
{

class PhysicsPlugin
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
  gz::sim::Entity drone_entity_{gz::sim::kNullEntity};

  // Drag coefficients
  double drag_linear_{0.1};
  double drag_angular_{0.01};

  // Ground effect
  bool ground_effect_enabled_{true};
  double ground_effect_h0_{0.3};  // reference height
};

}  // namespace drone_plugins

#endif  // DRONE_PLUGINS__PHYSICS_PLUGIN_HPP_
