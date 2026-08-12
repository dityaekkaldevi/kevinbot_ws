from setuptools import find_packages, setup

package_name = 'kevinbot_scripts'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ditya',
    maintainer_email='ditya@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'read_lidar = kevinbot_scripts.read_lidar:main',
            'read_imu = kevinbot_scripts.read_imu:main',
            'read_camera = kevinbot_scripts.read_camera:main',
            'detect_marker = kevinbot_scripts.detect_marker:main',
            'maze_solver = kevinbot_scripts.maze_solver:main',
        ],
    },
)
