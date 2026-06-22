# 딕셔너리, 오브젝트 이해

그린컴퓨터파이썬훈련 = {

}

그린컴퓨터파이썬훈련["훈련명"] = "파이썬시각화"
그린컴퓨터파이썬훈련["시간"] = "오후 7시"
그린컴퓨터파이썬훈련["훈련명"] = "파이썬기초 훈련 및 시각화"
 # [] 안에 "" 없이 입력시 변수값으로 인식, 때문에 key 값으로 인식시키기 위해서는 ""가 필요

print(그린컴퓨터파이썬훈련)

combined_data = {}

for key, value in 그린컴퓨터파이썬훈련.items():
    combined_data[key] = value

print(f"잘 옮겨줬나???? {combined_data}")


user_profile = {
    "name" : "홍길동",
    "age" : 30,
    "skills" : ["Python", "Web"]

}


print(user_profile["name"]) # 출력 : 홍길동
# Q. home 이라는 키에 신도림이란 값을 넣어주세요.
user_profile["home"] = "신도림"
# Q. age 키의 값을 40으로 수정
user_profile["age"] += 10 # 기존 값에 10을 더한다는 뜻
print(user_profile["age"])
# Q. skills 에 App 추가하기
# user_profile["skills"] = "App" # 리스트에 "App" 이 아닌 "A","p","p" 로 입력됨
# user_profile["skills"] += ["App"]
user_profile["skills"].append("App") # append 활용
user_profile["skills"][2] = "Figma" # ["skills"] 뒤 index 번호가 10일 경우, 2~9 까지는 빈 채로 10의 위치에 들어가게 됨
print(user_profile)

for i in range(1, 51):
    if i % 2 == 0:
        print(i)