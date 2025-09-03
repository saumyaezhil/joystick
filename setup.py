from setuptools import find_packages, setup

package_name = 'joystick_driver'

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
    maintainer='saumya',
    maintainer_email='saumya@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
        'joy_node = joystick_driver.joy_node:main',
        'joy_to_twist = joystick_driver.joy_to_twist:main',
        ],
    },
)
