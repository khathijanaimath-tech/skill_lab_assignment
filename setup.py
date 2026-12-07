from setuptools import find_packages, setup

package_name = 'skill_lab_assignment'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch',
         ['launch/skill_lab_launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='khathija nahimath',
    maintainer_email='khathijanaimath@gmail.com',
    description='ROS 2 publisher and subscriber assignment',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'talker = skill_lab_assignment.publisher:main',
            'listener = skill_lab_assignment.subscriber:main',
        ],
    },
)
