from glob import glob

from setuptools import setup

package_name = 'mm_mission'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/rviz', glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Codex-Crusader',
    maintainer_email='132352169+Codex-Crusader@users.noreply.github.com',
    description='Our Python nodes: the mission, the cube detector, and the helpers.',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'approach_test = mm_mission.approach_test:main',
            'cube_detector = mm_mission.cube_detector:main',
            'go_to_places = mm_mission.go_to_places:main',
            'mission = mm_mission.mission:main',
            'pick_place_test = mm_mission.pick_place_test:main',
        ],
    },
)
