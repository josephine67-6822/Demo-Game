# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define j = Character("Josephine", color="#c262da")
define s = Character("Sans", color="#3A84BE")
define f = Character("ฟ้าใส", color="#a6d0f0")

# The game starts here.

label start:

    $ score = 0

    play music "Beautiful Days.mp3" fadeout 1
    scene bg school_hallway
    show fahsai normal
    
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.



    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.



    # These display lines of dialogue.

    f "สวัสดีน้า"

    j "สวัสดี!"

    f "ช่วงนี้นอนไม่ค่อยหลับเลย..."

    j "เห๋ แย่เลยแบบนี้ ลองแก้ยังไงบ้างแล้วล่ะ?"

    f "ก็พยายามนอนให้ไว ดื่มอะไรอุ่นๆก่อนนอน ชาแคลโมมายด์? แล้วก็ออกกำลังกายมั้ง...แต่ยังนอนไม่หลับเลยอ่า T T "

    j "น่าสงสารจัง ลองทานแม็กนีเซียมรึยัง? ปรึกษาหมอแล้วลองทานก่อนนอนน่าจะช่วยได้นะ ช่วงนี้มีเรื่องเครียดรึเปล่า?"

    f "ยังเลยยย T T จะลองดูนะ ขอบคุณมาก!"

    f "เราไปกินข้าวกันมั้ย?"
menu:
    "ไปปปปป!":
        $ score += 1
        jump classroom_c1
    "เรากินมาแล้ว ขอขึ้นห้องก่อนนะฟ้าใส ไว้เจอกันน้า":
        jump classroom_c2
label classroom_c1:
    f "ร้านนี้อร่อยตลอดเลยนะเนี่ย!"
    f "เธอกินอะไรอ่ะ?"
menu:
    "ข้าวหมกไก่":
        $ score += 1
    "กินข้าวไง":
        $ score += 1
    "กินตีนมั้ง?":
        $ score -= 1
    "พะโล้หมู":
        $ score += 1
        jump end

label classroom_c2:
    j "อากาศดีจัง..."
    s "ฝนจะตกน่ะนะ?"
menu:
    "อื้ออ ชอบฝนตกน่ะ เย็น หอมดิน นายไม่ชอบหรอ?":
        $ score += 1
        s "นอนสบายจริงๆนั่นแหละ แต่ฉันไม่ค่อยชอบเปียกฝนเท่าไหร่"
        j "ตอนนี้เราอยู่ในอาคาร ปลอดภัยน่า ^ ^ "
        s "อาจารเรียกแล้ว ไว้เจอกันนะ"
    "อ่าวหรอ ไม่รู้เลยแหะว่าฝนจะตก":
        $ score -= 1
    
menu:
    "ไว้เจอกัน!":
        jump classroom_c1
    "นายว่างมั้ยเย็นนี้?":
        jump classroom_c2
        jump end




label end:
    if score == 2:
        jump trueend
    elif score == 1:
        jump goodend
    else:
        jump badend
label trueend:
    f "รู้ใจที่สุดเลย!! (True Ending)"
    return
label goodend:
    f "ชอบเธอจัง!! (Good Ending)"
    return
label badend:
    f " T T  (Bad Ending)"
# This ends the game.
return
