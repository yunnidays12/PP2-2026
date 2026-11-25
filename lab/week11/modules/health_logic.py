
from health_db import *

def print_info() :

    print("-----------------------------")
    print("1. 인원 추가")
    print("2. 목록 조회")
    print("3. 검색 및 상세조회")
    print("4. 수정 및 삭제")
    print("5. 통계조회")
    print("6. 파일에서 가져오기")
    print("7. 파일로 저장")
    print("0. 종료")
    print("-----------------------------")

def add_register(name, year, sex, heg, weg) :
    return Person(name, year, sex, heg, weg)

def serech_the_name(user_list, user_name) :
    for user in user_list :
        if user.name == user_name :
            return user.to_list()

    else : return "조회된 이름이 없습니다."

def retouch(user_list, user_name, forwhat, replace_thing) :

    keymapping = {1 : "name", 2 : "year", 3 : "sex", 4 : "heg", 5 : "weg"}

    for user in user_list :
        if user.name == user_name :
            setattr(user, keymapping[forwhat], replace_thing)
            
def statistics(user_list) :
    person_number = len(user_list)

    all_heg, all_weg, all_bmi = 0, 0, 0

    for person in user_list :
        all_heg += person.heg
        all_weg += person.weg
        all_bmi += person.bmi

    return (f"총인원 : {person_number}명\n"
            f"평균무게 : {round(all_heg / person_number, 3)}\n"
            f"평균키 : {round(all_heg / person_number, 3)}cm\n"
            f"평균 몸무게 : {round(all_weg/person_number, 3)}kg\n")