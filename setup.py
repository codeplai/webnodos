import os
from glob import glob
from setuptools import setup

package_name = 'puente'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/web', glob('web/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='unitree',
    maintainer_email='user@todo.com',
    description='Web dashboard for gas sensor topics via rosbridge',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'gas_web_server = puente.gas_web_server:main',
        ],
    },
)
