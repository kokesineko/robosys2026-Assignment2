from setuptools import find_packages, setup

package_name = 'bone_quiz'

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
    maintainer='Utaka Mantani',
    maintainer_email='uuu0321.m.tru@gmail.com',
    description='A ROS 2 package that publishes quizzes about bone name',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'quiz_publisher = bone_quiz.quiz_publisher:main'
        ],
    },
)
