from setuptools import find_packages, setup

package_name = 'smart_prosthetic_socket'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    package_data={'': ['py.typed']},
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='annis',
    maintainer_email='annis@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    'console_scripts': [
        'pressure_publisher = smart_prosthetic_socket.pressure_publisher:main',
        'pressure_subscriber = smart_prosthetic_socket.pressure_subscriber:main',
    ],
},
)
