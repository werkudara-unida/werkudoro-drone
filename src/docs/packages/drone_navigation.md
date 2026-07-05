# drone_navigation

Waypoint following, mission execution, and obstacle avoidance.

## Nodes

### waypoint_node

Follows a single waypoint.

| Topic | Type | Direction |
|-------|------|-----------|
| `/drone_state` | DroneState | Subscribe |
| `/waypoint` | Waypoint | Subscribe |
| `/target_position` | PoseStamped | Publish |

**Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `acceptance_radius` | 0.5 | Meters to consider "reached" |
| `max_speed` | 2.0 | Max movement speed |

### mission_node

Executes a mission (sequence of waypoints). Uses ROS 2 Actions.

| Topic/Action | Type | Direction |
|--------------|------|-----------|
| `/drone_state` | DroneState | Subscribe |
| `/target_position` | PoseStamped | Publish |
| `/execute_mission` | ExecuteMission | Action Server |

### obstacle_avoidance

Reacts to LiDAR data to avoid obstacles.

| Topic | Type | Direction |
|-------|------|-----------|
| `/lidar` | LaserScan | Subscribe |
| `/attitude_command` | TwistStamped | Subscribe/Publish |

**Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `safe_distance` | 2.0 | Minimum distance to obstacles |
| `avoidance_speed` | 1.0 | Speed when avoiding |
| `enabled` | true | Enable/disable |

## Missions

Missions are defined in YAML. See `config/missions/sample_mission.yaml`.
