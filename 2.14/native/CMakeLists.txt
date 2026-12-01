cmake_minimum_required(VERSION 3.20)
project(ahmdev_native VERSION 2.14.0 LANGUAGES C CXX)
include(CTest)

add_library(ahmdev_c_runtime STATIC src/ahmdev_c_runtime.c)
target_include_directories(ahmdev_c_runtime PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/src)
target_compile_features(ahmdev_c_runtime PUBLIC c_std_11)
if(MSVC)
    target_compile_options(ahmdev_c_runtime PRIVATE /W4)
else()
    target_compile_options(ahmdev_c_runtime PRIVATE -Wall -Wextra -Wpedantic)
endif()

add_library(ahmdev_native SHARED src/ahmdev_native.cpp)
target_include_directories(ahmdev_native PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
target_include_directories(ahmdev_native PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/src)
target_link_libraries(ahmdev_native PRIVATE ahmdev_c_runtime)
target_compile_features(ahmdev_native PUBLIC cxx_std_20)
set_target_properties(ahmdev_native PROPERTIES
    CXX_VISIBILITY_PRESET hidden
    VISIBILITY_INLINES_HIDDEN YES
    WINDOWS_EXPORT_ALL_SYMBOLS ON
)
if(MSVC)
    target_compile_options(ahmdev_native PRIVATE /W4 /permissive-)
else()
    target_compile_options(ahmdev_native PRIVATE -Wall -Wextra -Wpedantic)
endif()

if(BUILD_TESTING)
    add_executable(ahmdev_native_tests tests/native_tests.cpp)
    target_link_libraries(ahmdev_native_tests PRIVATE ahmdev_native)
    target_compile_features(ahmdev_native_tests PRIVATE cxx_std_20)
    add_test(NAME ahmdev_native_tests COMMAND ahmdev_native_tests)
    add_executable(ahmdev_c_runtime_tests tests/c_runtime_tests.c)
    target_link_libraries(ahmdev_c_runtime_tests PRIVATE ahmdev_c_runtime)
    target_compile_features(ahmdev_c_runtime_tests PRIVATE c_std_11)
    add_test(NAME ahmdev_c_runtime_tests COMMAND ahmdev_c_runtime_tests)
endif()
