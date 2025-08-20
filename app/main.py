import dataclasses
import pickle
from datetime import datetime


@dataclasses.dataclass
class Specialty:
    name: str
    number: int


@dataclasses.dataclass
class Student:
    first_name: str
    last_name: str
    birth_date: datetime
    average_mark: float
    has_scholarship: bool
    phone_number: str
    address: str


@dataclasses.dataclass
class Group:
    specialty: Specialty
    course: int
    students: list[Student]


def write_groups_information(group_list: list[Group]) -> int:
    with open("groups.pickle", "wb") as pickle_file1:
        pickle.dump(group_list, pickle_file1)
        student_count = (
            max([len(group.students) for group in group_list]) if group_list else 0
        )
        return student_count


def write_students_information(students_list: list[Student]) -> int:
    with open("students.pickle", "wb") as pickle_file2:
        pickle.dump(students_list, pickle_file2)
        student_count = len(students_list) if students_list else 0
        return student_count


def read_groups_information() -> set:
    with open("groups.pickle", "rb") as pickle_file:
        data = pickle.load(pickle_file)
        specialty_list = set([group.specialty.name for group in data])
        return specialty_list


def read_students_information() -> list[Student]:
    with open("students.pickle", "rb") as pickle_file:
        data = pickle.load(pickle_file)
        return data
