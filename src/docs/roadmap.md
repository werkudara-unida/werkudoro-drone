# Roadmap

## Phase 1: Foundation ✅
- [x] Workspace structure (10 packages)
- [x] Git repository setup
- [x] drone_interfaces (msgs, srvs, actions)
- [x] drone_utils (math helpers)
- [x] drone_description (URDF model)
- [x] drone_plugins (motor + physics C++ plugins)
- [x] drone_control (PID + mixer)
- [x] drone_gazebo (worlds + launch)
- [x] drone_bringup (startup)
- [x] drone_navigation (waypoint + mission)
- [x] drone_vision (camera node)
- [x] drone_ai (TFLite detector)
- [x] Documentation

## Phase 2: Build & Test 🔲
- [ ] Install ROS 2 Jazzy + Gazebo Harmonic on Arch
- [ ] Build all packages with colcon
- [ ] Spawn drone in Gazebo without errors
- [ ] Verify TF tree
- [ ] Verify sensor topics publish data

## Phase 3: Control Tuning 🔲
- [ ] Tune altitude PID for stable hover
- [ ] Tune attitude PID (roll/pitch/yaw)
- [ ] Achieve 60-second stable hover
- [ ] Test manual keyboard control
- [ ] Implement drone_state_publisher node

## Phase 4: Navigation 🔲
- [ ] Test waypoint following
- [ ] Test mission execution
- [ ] Test obstacle avoidance
- [ ] Add more mission types

## Phase 5: Vision & AI 🔲
- [ ] Verify camera stream in RViz
- [ ] Test OpenCV processing pipeline
- [ ] Add TFLite model for object detection
- [ ] Implement object tracking

## Phase 6: Polish 🔲
- [ ] Add wind disturbance plugin
- [ ] Add battery model
- [ ] Add landing gear to URDF
- [ ] Sim-to-Real documentation
- [ ] Performance profiling

## Stretch Goals 🔲
- [ ] Multi-drone (swarm)
- [ ] PX4 integration (comparison)
- [ ] Hardware-in-the-loop simulation
- [ ] ROS 2 Control integration
