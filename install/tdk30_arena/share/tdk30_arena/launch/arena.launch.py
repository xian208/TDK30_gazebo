import os
import random
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import ExecuteProcess, TimerAction

def generate_launch_description():

    pkg_share = get_package_share_directory('tdk30_arena')
    world_file = os.path.join(pkg_share, 'worlds', 'tdk30.sdf')
    mesh_path = os.path.join(pkg_share, 'meshes', 'third_straw_rolls.STL')

    # 啟動 Gazebo
    ign_sim = ExecuteProcess(
        cmd=['ign', 'gazebo', '-r', world_file],
        output='screen'
    )

    stl_cx = (240.40 + 490.40) / 2 * 0.001   # 0.3654
    stl_cz = (786.44 + 906.25) / 2 * 0.001   # 0.8463
    gz = 0      

    sw_x_points = [627.90, 1015.40, 1402.90, 1790.40, 2177.90, 2565.40, 2952.90]
    sw_z_points = [726.40, 1146.40, 1566.40, 1986.40]

    grid = []
    for sz in sw_z_points:
        for sx in sw_x_points:
            gx = sx * 0.001 - stl_cx
            gy = -(sz * 0.001 - stl_cz)  # ← 負號
            grid.append((gx, gy, gz))

    random.shuffle(grid)
    spawn_points = grid[:10]

    # 為每個稻草卷建 sdf 檔並 spawn
    spawn_actions = []
    for i, (x, y, z) in enumerate(spawn_points):
        yaw = random.uniform(0, 3.14159)

        sdf = f"""<?xml version="1.0" ?>
        <sdf version="1.6">
        <model name="straw_roll_{i+1}">
            <static>true</static>
            <pose>{x} {y} {z} 1.5708 0 0</pose>
            <link name="link">
            <collision name="collision">
                <geometry>
                <mesh>
                    <uri>{mesh_path}</uri>
                    <scale>0.001 0.001 0.001</scale>
                </mesh>
                </geometry>
            </collision>
            <visual name="visual">
                <geometry>
                <mesh>
                    <uri>{mesh_path}</uri>
                    <scale>0.001 0.001 0.001</scale>
                </mesh>
                </geometry>
                <material><ambient>0.8 0.7 0.2 1</ambient></material>
            </visual>
            </link>
        </model>
        </sdf>"""

        tmp_file = f'/tmp/straw_roll_{i+1}.sdf'
        with open(tmp_file, 'w') as f:
            f.write(sdf)

        spawn_actions.append(
            TimerAction(
                period=4.0 + i * 0.5,  # 4秒後開始，每個間隔0.5秒
                actions=[
                    ExecuteProcess(
                        cmd=[
                            'ign', 'service',
                            '-s', '/world/tdk30_arena/create',
                            '--reqtype', 'ignition.msgs.EntityFactory',
                            '--reptype', 'ignition.msgs.Boolean',
                            '--timeout', '5000',
                            '--req', f'sdf_filename: "{tmp_file}"'
                        ],
                        output='screen'
                    )
                ]
            )
        )

    return LaunchDescription([
        ign_sim,
        *spawn_actions,
    ])