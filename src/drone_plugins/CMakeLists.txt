cmake_minimum_required(VERSION 3.8)
project(drone_plugins)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)
find_package(gz-sim8 REQUIRED)
find_package(gz-transport8 REQUIRED)
find_package(gz-common5 REQUIRED)
find_package(gz-math7 REQUIRED)
find_package(rclcpp REQUIRED)
find_package(drone_interfaces REQUIRED)

# Motor plugin
add_library(motor_plugin SHARED src/motor_plugin.cpp)
target_include_directories(motor_plugin PUBLIC include)
target_link_libraries(motor_plugin
  gz-sim8::gz-sim8
  gz-transport8::gz-transport8
  gz-common5::gz-common5
  gz-math7::gz-math7
  rclcpp::rclcpp
  drone_interfaces::drone_interfaces__rosidl_typesupport_cpp
)
ament_target_dependencies(motor_plugin rclcpp drone_interfaces)

# Physics plugin
add_library(physics_plugin SHARED src/physics_plugin.cpp)
target_include_directories(physics_plugin PUBLIC include)
target_link_libraries(physics_plugin
  gz-sim8::gz-sim8
  gz-transport8::gz-transport8
  gz-common5::gz-common5
  gz-math7::gz-math7
)

install(TARGETS motor_plugin physics_plugin
  DESTINATION lib
)

install(DIRECTORY include/
  DESTINATION include
)

install(DIRECTORY urdf
  DESTINATION share/${PROJECT_NAME}
)

ament_package()
