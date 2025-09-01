import turtle

screen=turtle.Screen()
screen.screensize(500,500)
screen.title('Converter')

turtle.speed(0)
turtle.ht()
turtle.penup()

intext=turtle.Turtle()
intext.ht()
intext.speed(0)
intext.penup()
outtext=turtle.Turtle()
outtext.ht()
outtext.speed(0)
outtext.penup()
startbutton=turtle.Turtle()
startbutton.ht()
startbutton.speed(0)
startbutton.penup()
convertbutton=turtle.Turtle()
convertbutton.ht()
convertbutton.speed(0)
convertbutton.penup()

def button(x,y,text,colour,t):
    t.setpos(x,y)
    t.fillcolor(colour)
    t.begin_fill()
    t.pendown()
    t.goto(x+200,y)
    t.goto(x+200,y-50)
    t.goto(x,y-50)
    t.goto(x,y)
    t.end_fill()
    t.penup()
    t.goto(x+100,y-35)
    t.write(text,align='center',font=(20))

def turtletext(x,y,text):
    turtle.goto(x,y)
    turtle.write(text,align='center',font=(20))

def inputtext(text):
    intext.clear()
    intext.goto(-200,215)
    intext.write(text,align='center',font=(20))
    
def outputtext(text):
    text=str(text).lstrip('0')
    if text=='':
        text='0'
    outtext.clear()
    outtext.goto(200,215)
    outtext.write(text,align='center',font=(20))    

def mousepos(event):
    global x
    global y
    x = (event.x - turtle.window_width() / 2)
    y = (-event.y + turtle.window_height() / 2)

def buttonreset(x):
    for i in range(0,len(x)):
        button(x[i][0],x[i][1],x[i][2],x[i][3],turtle)

def startreset(clicked):
    global buttonpos
    startbutton.clear()
    newbutton=buttonpos[clicked]
    newbutton[3]='#16f216'
    button(newbutton[0],newbutton[1],newbutton[2],newbutton[3],startbutton)

def convertreset(clicked):
    global buttonpos
    convertbutton.clear()
    newbutton=buttonpos[clicked]
    newbutton[3]='#16f216'
    button(newbutton[0],newbutton[1],newbutton[2],newbutton[3],convertbutton)

def numinput(message):
    global num
    num=screen.textinput('Input',message)
    inputtext(num)

def todec(num,base):
    num=list(num)
    temp=0
    for i in range(0,len(num)):
        num[i]=ord(num[i])-48
        if num[i]>9:
            num[i]-=7
        temp+=num[i]
        temp=temp*base
    temp=int(temp/base)
    outputtext(temp)

def bintohex(num):
    if (len(num)%4)!=0:
        num=((4-(len(num)%4))*'0')+str(num)
    numlist=[]
    for i in range(0,len(num),4):
        numlist.append(num[i:i+4])
    pos=0
    numhex=''
    for i in range(0,len(numlist)):
        pos=binhex.index(numlist[i])
        numhex=numhex+str(binhex[pos+1])
    outputtext(numhex)

def decto(num,base):
    temp=0
    convertnum=''
    while num!=0:
        temp=int(num)%int(base)
        if temp>9:
            temp+=55
            temp=chr(temp)
        convertnum=str(temp)+str(convertnum)
        num=int(num)//int(base)
    outputtext(convertnum)

def hextobin(num):
    num=list(num)
    pos=0
    numbin=''
    for i in range(0,len(num)):
        pos=binhex.index(num[i])
        numbin=numbin+str(binhex[pos-1])
    outputtext(numbin)

def convert():
    global num
    global bases
    if bases[0]==2:
        if all(x in allowed[0:2] for x in num):
            if bases[1]==2:
                outputtext(num)
            elif bases[1]==10:
                todec(num,2)
            elif bases[1]==16:
                bintohex(num)
        else:
            numinput('Enter a valid number')
    elif bases[0]==10:
        if all(x in allowed[0:10] for x in num):
            if bases[1]==2:
                decto(num,2)
            elif bases[1]==10:
                outputtext(num)
            elif bases[1]==16:
                decto(num,16)
        else:
            numinput('Enter a valid number')
    elif bases[0]==16:
        num=num.upper()
        if all(x in allowed for x in num):
            if bases[1]==2:
                hextobin(num)
            elif bases[1]==10:
                todec(num,16)
            elif bases[1]==16:
                outputtext(num)
        else:
            numinput('Enter a valid number')
            
def click(a,b):
    global x
    global y
    global bases
    if x<=-200 and y<=-280:
        screen.bye()
    elif y>=150 and y<=200:
        if x<=-100 and x>=-300:
            numinput('')
        elif x>=100 and x<=300:
            convert()
    elif x<=-100 and x>=-300:
        if y<=0 and y>=-50:
            bases[0]=2
            startreset(0)
        elif y<=-100 and y>=-150:
            bases[0]=10
            startreset(2)
        elif y<=-200 and y>=-250:
            bases[0]=16
            startreset(4)
    elif x>=100 and x<=300:
        if y<=0 and y>=-50:
            bases[1]=2
            convertreset(1)
        elif y<=-100 and y>=-150:
            bases[1]=10
            convertreset(3)
        elif y<=-200 and y>=-250:
            bases[1]=16
            convertreset(5)

text=[[-200,265,'Input'],[200,265,'Output'],
      [-200,15,'Starting base'],[200,15,'Converted base']]

binhex=['0000','0','0001','1','0010','2','0011','3',
        '0100','4','0101','5','0110','6','0111','7',
        '1000','8','1001','9','1010','A','1011','B',
        '1100','C','1101','D','1110','E','1111','F']

num='0'
bases=[0,0]
allowed='0123456789ABCDEF'

for i in range(0,len(text)):
    turtletext(text[i][0],text[i][1],text[i][2])

buttonpos=[[-300,0,'Binary','#3ca7cf'],[100,0,'Binary','#3ca7cf'],
           [-300,-100,'Decimal','#3ca7cf'],[100,-100,'Decimal','#3ca7cf'],
           [-300,-200,'Hexadecimal','#3ca7cf'],[100,-200,'Hexadecimal','#3ca7cf'],
           [-300,200,'Chnage input','#3ca7cf'],[100,200,'Convert','#3ca7cf'],
           [-300,250,'','#e87217'],[100,250,'','#e87217'],
           [-400,-280,'Quit','#bd1a11']]

screen.onclick(click)

buttonreset(buttonpos)
turtle.getcanvas().bind("<Motion>", mousepos)
screen.listen()
