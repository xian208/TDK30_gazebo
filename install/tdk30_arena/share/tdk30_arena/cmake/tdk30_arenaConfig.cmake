# generated from ament/cmake/core/templates/nameConfig.cmake.in

# prevent multiple inclusion
if(_tdk30_arena_CONFIG_INCLUDED)
  # ensure to keep the found flag the same
  if(NOT DEFINED tdk30_arena_FOUND)
    # explicitly set it to FALSE, otherwise CMake will set it to TRUE
    set(tdk30_arena_FOUND FALSE)
  elseif(NOT tdk30_arena_FOUND)
    # use separate condition to avoid uninitialized variable warning
    set(tdk30_arena_FOUND FALSE)
  endif()
  return()
endif()
set(_tdk30_arena_CONFIG_INCLUDED TRUE)

# output package information
if(NOT tdk30_arena_FIND_QUIETLY)
  message(STATUS "Found tdk30_arena: 0.0.0 (${tdk30_arena_DIR})")
endif()

# warn when using a deprecated package
if(NOT "" STREQUAL "")
  set(_msg "Package 'tdk30_arena' is deprecated")
  # append custom deprecation text if available
  if(NOT "" STREQUAL "TRUE")
    set(_msg "${_msg} ()")
  endif()
  # optionally quiet the deprecation message
  if(NOT ${tdk30_arena_DEPRECATED_QUIET})
    message(DEPRECATION "${_msg}")
  endif()
endif()

# flag package as ament-based to distinguish it after being find_package()-ed
set(tdk30_arena_FOUND_AMENT_PACKAGE TRUE)

# include all config extra files
set(_extras "")
foreach(_extra ${_extras})
  include("${tdk30_arena_DIR}/${_extra}")
endforeach()
