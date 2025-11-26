import random
import string

def generate_password(length: int, include_digits: bool = True, include_special: bool = True) -> str:
    """
    랜덤 비밀번호 생성 함수
    
    Args:
        length (int): 비밀번호 길이 (8~20자리)
        include_digits (bool): 숫자 포함 여부 (기본값: True)
        include_special (bool): 특수문자 포함 여부 (기본값: True)
    
    Returns:
        str: 생성된 비밀번호
    
    Raises:
        ValueError: 길이가 8~20 범위를 벗어난 경우
    """
    if not 8 <= length <= 20:
        raise ValueError("비밀번호 길이는 8~20자리여야 합니다.")
    
    # 기본 문자 (대소문자)
    characters = string.ascii_letters
    
    # 숫자 추가
    if include_digits:
        characters += string.digits
    
    # 특수문자 추가
    if include_special:
        characters += string.punctuation
    
    # 적어도 하나의 문자는 포함되어야 함
    if not characters:
        raise ValueError("최소 하나의 문자 유형을 포함해야 합니다.")
    
    # 비밀번호 생성
    password = ''.join(random.choice(characters) for _ in range(length))
    
    return password


def main():
    """
    사용자 상호작용 메인 함수
    """
    print("=" * 40)
    print("랜덤 비밀번호 생성기")
    print("=" * 40)
    
    # 길이 입력
    while True:
        try:
            length = int(input("\n비밀번호 길이를 입력하세요 (8~20자리): "))
            if 8 <= length <= 20:
                break
            else:
                print("❌ 8~20 범위의 숫자를 입력해주세요.")
        except ValueError:
            print("❌ 숫자를 입력해주세요.")
    
    # 숫자 포함 여부
    while True:
        include_digits = input("\n숫자를 포함하시겠습니까? (y/n): ").lower()
        if include_digits in ['y', 'n']:
            include_digits = include_digits == 'y'
            break
        print("❌ 'y' 또는 'n'을 입력해주세요.")
    
    # 특수문자 포함 여부
    while True:
        include_special = input("특수문자를 포함하시겠습니까? (y/n): ").lower()
        if include_special in ['y', 'n']:
            include_special = include_special == 'y'
            break
        print("❌ 'y' 또는 'n'을 입력해주세요.")
    
    # 비밀번호 생성 및 출력
    try:
        password = generate_password(length, include_digits, include_special)
        print("\n" + "=" * 40)
        print(f"생성된 비밀번호: {password}")
        print("=" * 40)
    except ValueError as e:
        print(f"\n❌ 오류: {e}")


if __name__ == "__main__":
    main()
