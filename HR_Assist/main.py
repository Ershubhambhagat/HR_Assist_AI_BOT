print("start")
from HR_Assist.pipeline import ask,build_hr_assistance
print("start2")
def main():
    print("Building the HR Policy Assistant ")
    agent=build_hr_assistance()
    print("\n Ready to use \n ")

    demo_qustion=["How many paid annual leave days do i get?",
                  "Can i work from home everyday?"
                  ]
    
    for qustion in demo_qustion:
        print("="*60)
        print("Qustion",qustion)
        print("="*60)
        answer=ask(agent,qustion)
        print("answer",answer)
        print("="*60)
        print()

if __name__=="__main__":
    main()
