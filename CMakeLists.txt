cmake_minimum_required(VERSION 3.8)
project(gps_anchor)

# Dependencies
find_package(ament_cmake REQUIRED)
find_package(ament_cmake_python REQUIRED)

# --- Install config, launch, and rviz directories ---
install(DIRECTORY
  launch
  rviz
  DESTINATION share/${PROJECT_NAME}
)

# --- Install Python modules (for imports in Python) ---
ament_python_install_package(${PROJECT_NAME})

# --- Install Python executables (ROS2 nodes) ---
install(PROGRAMS
  gps_anchor/fake_gp_origin.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME fake_gp_origin
)

install(PROGRAMS
  gps_anchor/fixed_gps_publisher.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME fixed_gps_publisher
)

install(PROGRAMS
  gps_anchor/gps_polygon_collector.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME gps_polygon_collector
)

install(PROGRAMS 
  gps_anchor/coverage_client.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME coverage_client
)

install(PROGRAMS
  gps_anchor/stc_coverage_planner.py
  DESTINATION lib/${PROJECT_NAME}
  RENAME stc_coverage_planner
)

# --- Install offline map tiles, if present (they are not kept in Git) ---
if(EXISTS "${CMAKE_CURRENT_SOURCE_DIR}/offline_tiles")
  install(DIRECTORY offline_tiles/
    DESTINATION share/${PROJECT_NAME}/offline_tiles
  )
endif()

if(BUILD_TESTING)
  find_package(ament_cmake_pytest REQUIRED)
  ament_add_pytest_test(test_stc_coverage_planner
    test/test_stc_coverage_planner.py
  )
endif()

ament_package()
