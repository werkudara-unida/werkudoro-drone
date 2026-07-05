cmake_minimum_required(VERSION 3.8)
project(drone_interfaces)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(action_msgs REQUIRED)

set(MSG_FILES
  "msg/MotorCommand.msg"
  "msg/DroneState.msg"
  "msg/Waypoint.msg"
  "msg/Mission.msg"
)

set(SRV_FILES
  "srv/SetMode.srv"
  "srv/SetAltitude.srv"
)

set(ACTION_FILES
  "action/ExecuteMission.action"
)

rosidl_generate_interfaces(${PROJECT_NAME}
  ${MSG_FILES}
  ${SRV_FILES}
  ${ACTION_FILES}
  DEPENDENCIES std_msgs geometry_msgs action_msgs
  ADD_LINTertest
)

ament_package()
