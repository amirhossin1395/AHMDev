cmake_minimum_required(VERSION 3.20)
project(ahmdev_native VERSION 2.14.0 LANGUAGES CXX)

include(CTest)
add_library(ahmdev_native SHARED src/ahmdev_native.cpp)
target_include_directories(ahmdev_native PUBLIC ${CMAKE_CURRENT_SOURCE_DIR}/include)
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
endif()
