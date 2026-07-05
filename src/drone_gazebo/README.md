# drone_gazebo

Gazebo worlds and simulation launch.

## Architecture

```
sim.launch.py → Gazebo server + client + bridge + spawn
worlds/       → SDF world files
```

## Dependencies

- gz-sim8
- ros_gz_sim, ros_gz_bridge
- robot_state_publisher
- xacro
- drone_description

## Usage

```bash
ros2 launch drone_gazebo sim.launch.py world:=outdoor
```

## Known Issues

- Outdoor world uses Fuel models (requires internet)

## Future Work

- Add custom worlds
- Add wind simulation
- Add time-of-day lighting
