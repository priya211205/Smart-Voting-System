from flask import Flask, render_template, flash, request,session
from wtforms import Form, TextField, TextAreaField, validators, StringField, SubmitField
from werkzeug.utils import secure_filename
import mysql.connector
import datetime
import hashlib
import tkinter.messagebox
#import os, shutil
from tkinter import *
import cv2
import csv
import os
import numpy as np
from PIL import Image,ImageTk
import pandas as pd
import datetime
import time

app = Flask(__name__)
app.config.from_object(__name__)
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'

class Block:
    blockNo = 0
    data = None
    next = None
    hash = None
    nonce = 0
    previous_hash = 0x0
    timestamp = datetime.datetime.now()

    def __init__(self, data):
        self.data = data

    def hash(self):
        h = hashlib.sha256()
        h.update(
        str(self.nonce).encode('utf-8') +
        str(self.data).encode('utf-8') +
        str(self.previous_hash).encode('utf-8') +
        str(self.timestamp).encode('utf-8') +
        str(self.blockNo).encode('utf-8')
        )
        return h.hexdigest()

    def __str__(self):
        return "Block Hash: " + str(self.hash()) + "\nBlockNo: " + str(self.blockNo) + "\nBlock Data: " + str(self.data) + "\nHashes: " + str(self.nonce) + "\n--------------"

class Blockchain:

    diff = 20
    maxNonce = 2**32
    target = 2 ** (256-diff)

    block = Block("Genesis")
    dummy = head = block

    def add(self, block):

        block.previous_hash = self.block.hash()
        block.blockNo = self.block.blockNo + 1

        self.block.next = block
        self.block = self.block.next

    def mine(self, block):
        for n in range(self.maxNonce):
            if int(block.hash(), 16) <= self.target:
                self.add(block)
                print(block)
                break
            else:
                block.nonce += 1

#blockchain = Blockchain()
class ReusableForm(Form):
    name = TextField('Name:', validators=[validators.required()])


@app.route("/")
def homepage():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from candidate")
    data = cursor.fetchall()

    return render_template('index.html', data=data)


    #return render_template('index.html')

@app.route("/adminlog")
def adminlog():

    return render_template('adminlog.html')
@app.route("/pooling")
def pooling():

    return render_template('pooling.html')

@app.route("/adddate")
def adddate():

    return render_template('adddate.html')


@app.route("/eca")
def eca():

    return render_template('eca.html')

@app.route("/userlog")
def userlog():

    return render_template('login.html')

@app.route("/addpooling")
def addpooling():

    return render_template('addpooling.html')
@app.route("/addvoter")
def addvoter():

    return render_template('addvoter.html')
@app.route("/uview")
def uview():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from register where status>='1'");
    data = cursor.fetchall()


    return render_template('uview.html',data=data)

@app.route("/officerhome")
def officerhome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from edate")
    data = cursor.fetchall()

    return render_template('officerhome.html',data=data)


@app.route("/register")
def register():

    return render_template('register.html')
@app.route("/adminlogin",methods=['GET','POST'])
def adminlogin():
    if request.method == 'POST':
        uname=request.form['uname']
        password=request.form['password']
        print(uname)
        print(password)
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from admin where uname='"+uname+"' and password='"+password+"'")
        data=cursor.fetchone()
        if data is None:
            return "user name and password incorrect"
        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor = conn.cursor()
            cursor.execute("select * from edate")
            data = cursor.fetchall()

            return render_template('admin.html', data=data)

@app.route("/officerlogin",methods=['GET','POST'])
def officerlogin():
    if request.method == 'POST':
        uname=request.form['uname']
        password=request.form['password']
        print(uname)
        print(password)
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from officer where uname='"+uname+"' and password='"+password+"'")
        data=cursor.fetchone()
        if data is None:
            return "user name and password incorrect"
        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor = conn.cursor()
            cursor.execute("select * from edate")
            data = cursor.fetchall()

            return render_template('officerhome.html', data=data)
@app.route("/addpool",methods=['GET','POST'])
def addpool():
    if request.method == 'POST':
        ptype=request.form['ptype']
        name=request.form['name']
        fname=request.form['fname']
        gender=request.form['gender']
        state = request.form['state']

        city = request.form['city']


        address = request.form['address']
        email = request.form['email']
        pnumber = request.form['pnumber']
        uname = request.form['uname']
        password = request.form['password']


        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute(
            "insert into officer values('','" + name + "','"+fname+"','" + gender + "','" + address + "','" + city + "','" + state + "','" + pnumber + "','" + uname + "','"+password+"','"+email+"','"+ptype+"')")
        conn.commit()
        conn.close()
        return render_template('admin.html')


@app.route("/ecalogin", methods=['GET', 'POST'])
def ecalogin():
    if request.method == 'POST':
        uname = request.form['uname']
        password = request.form['password']
        print(uname)
        print(password)
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from admin where uname='" + uname + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            return "user name and password incorrect"
        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor = conn.cursor()
            cursor.execute("select * from register where status='0'")
            data = cursor.fetchall()

            return render_template('ecahome.html', data=data)


@app.route("/adminhome")
def adminhome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from edate")
    data = cursor.fetchall()

    return render_template('admin.html', data=data)

@app.route("/ecahome")
def ecahome():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from register where status='0'")
    data = cursor.fetchall()

    return render_template('ecahome.html', data=data)


@app.route("/add")
def add():
    id = request.args.get('id')
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("update register set status='1' where id='"+id+"'")
    conn.commit()
    conn.close()
    return "change"

@app.route("/candidate",methods=['GET','POST'])
def candidate():
    if request.method == 'POST':
        name=request.form['name']
        area=request.form['area']
        pname = request.form['pname']
        f = request.files['file']
        f.save("static/uploads/" + secure_filename(f.filename))
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("insert into candidate value('','"+name+"','"+area+"','"+pname+"','"+f.filename+"','','')")
        conn.commit()
        conn.close()
        return render_template("save.html");


@app.route("/edate",methods=['GET','POST'])
def edate():
    if request.method == 'POST':
        name=request.form['name']
        date=request.form['date']

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("insert into edate value('','"+name+"','"+date+"')")
        conn.commit()
        conn.close()
        return render_template("save.html");



@app.route("/register1",methods=['GET','POST'])
def studentregister():
    if request.method == 'POST':
        name=request.form['name']
        fname=request.form['fname']
        gender=request.form['gender']
        state = request.form['state']
        anumber = request.form['anumber']
        city = request.form['city']


        address = request.form['address']
        email = request.form['email']
        pnumber = request.form['pnumber']
        uname = request.form['uname']


        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute(
            "insert into register values('','" + name + "','"+fname+"','" + gender + "','" + address + "','" + city + "','" + state + "','" + pnumber + "','" + anumber + "','" + uname + "','"+email+"','','','','0','')")
        conn.commit()
        conn.close()


        cam = cv2.VideoCapture(0)
        cam.set(3, 640)  # set video width
        cam.set(4, 480)  # set video height

        # make sure 'haarcascade_frontalface_default.xml' is in the same folder as this code
        face_detector = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

        # For each person, enter one numeric face id (must enter number start from 1, this is the lable of person 1)


        face_id = anumber
        print(face_id)

        print("\n [INFO] Initializing face capture. Look the camera and wait ...")
        # Initialize individual sampling face count
        count = 0
        while (True):

            ret, img = cam.read()
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = face_detector.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
                count += 1

                # Save the captured image into the datasets folder
                cv2.imwrite("dataset/User." + str(face_id) + '.' + str(count) + ".jpg", gray[y:y + h, x:x + w])

                cv2.imshow('image', img)

            k = cv2.waitKey(100) & 0xff  # Press 'ESC' for exiting video
            if k == 27:
                break
            elif count >= 30:  # Take 30 face sample and stop video
                break
        # Do a bit of cleanup
        print("\n [INFO] Exiting Program and cleanup stuff")
        cam.release()
        cv2.destroyAllWindows()
        path = 'dataset'

        recognizer = cv2.face.LBPHFaceRecognizer_create()
        detector = cv2.CascadeClassifier("haarcascade_frontalface_default.xml");

        def getImagesAndLabels(path):

            imagePaths = [os.path.join(path, f) for f in os.listdir(path)]
            faceSamples = []
            ids = []

            for imagePath in imagePaths:

                PIL_img = Image.open(imagePath).convert('L')  # convert it to grayscale
                img_numpy = np.array(PIL_img, 'uint8')

                id = int(os.path.split(imagePath)[-1].split(".")[1])
                faces = detector.detectMultiScale(img_numpy)

                for (x, y, w, h) in faces:
                    faceSamples.append(img_numpy[y:y + h, x:x + w])
                    ids.append(id)

            return faceSamples, ids

        print("\n [INFO] Training faces. It will take a few seconds. Wait ...")
        faces, ids = getImagesAndLabels(path)
        recognizer.train(faces, np.array(ids))

        # Save the model into trainer/trainer.yml
        recognizer.write('trainer/trainer.yml')  # recognizer.save() worked on Mac, but not on Pi

        # Print the numer of faces trained and end program
        print("\n [INFO] {0} faces trained. Exiting Program".format(len(np.unique(ids))))
        return render_template("reg.html")
@app.route("/addcandidate")
def addcandidate():



    return render_template('candidate.html')
@app.route("/result")
def result():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from candidate")
    data = cursor.fetchall()

    return render_template('result.html', data=data)


    return render_template('result.html')
@app.route("/viewcan")
def viewcan():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from candidate")
    data = cursor.fetchall()

    return render_template('viewcan.html', data=data)



@app.route("/viewuser")
def viewuser():
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
    cursor = conn.cursor()
    cursor.execute("select * from register where status>='1'");
    data=cursor.fetchall()
    return render_template('viewuser.html',data=data)
@app.route("/userlogin",methods=['GET','POST'])
def userlogin():
    if request.method == 'POST':
        uname=request.form['uname']
        password=request.form['password']
        print(uname)
        print(password)
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from register where uname='"+uname+"' and anumber='"+password+"'")
        data=cursor.fetchone()
        if data is None:
            return "user name and password incorrect"
        else:
            session['uid'] = data[0]

            return render_template('login1.html', data=data)
@app.route("/login1",methods=['GET','POST'])
def login1():
    if request.method == 'POST':
        now = time.time()  ###For calculate seconds of video
        future = now + 60
        uid=request.form['uid']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from register where id='" + str(uid) + "'")
        data1 = cursor.fetchone()
        cname=data1[5]

        print(uid)


        my_list = ['']


        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from register")
        data = cursor.fetchall()
        print(data)
        for data1 in data:
            my_list.append(data1[2])
        print(my_list)


        import cv2
        import numpy as np
        import os

        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read('trainer/trainer.yml')  # load trained model
        cascadePath = "haarcascade_frontalface_default.xml"
        faceCascade = cv2.CascadeClassifier(cascadePath);

        font = cv2.FONT_HERSHEY_SIMPLEX

        # iniciate id counter, the number of persons you want to include
        id = 0  # two persons (e.g. Jacob, Jack)

        names = my_list  # key in names, start from the second place, leave first empty

        # Initialize and start realtime video capture
        cam = cv2.VideoCapture(0)
        cam.set(3, 640)  # set video widht
        cam.set(4, 480)  # set video height

        # Define min window size to be recognized as a face
        minW = 0.1 * cam.get(3)
        minH = 0.1 * cam.get(4)

        while True:

            ret, img = cam.read()

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            faces = faceCascade.detectMultiScale(
                gray,
                scaleFactor=1.2,
                minNeighbors=5,
                minSize=(int(minW), int(minH)),
            )

            for (x, y, w, h) in faces:

                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

                id, confidence = recognizer.predict(gray[y:y + h, x:x + w])

                # Check if confidence is less them 100 ==> "0" is perfect match
                if (confidence < 50):
                    id1=id

                    #id = names[id]
                    confidence = "  {0}%".format(round(100 - confidence))


                else:
                    id = "unknown"
                    confidence = "  {0}%".format(round(100 - confidence))

                cv2.putText(img, str(id), (x + 5, y - 5), font, 1, (255, 255, 255), 2)
                cv2.putText(img, str(confidence), (x + 5, y + h - 5), font, 1, (255, 255, 0), 1)

            cv2.imshow('camera', img)
            print(id)
             
            if time.time() > future:
                break

            k = cv2.waitKey(10) & 0xff  # Press 'ESC' for exiting video
            if k == 27:
                break

        # Do a bit of cleanup
        print("\n [INFO] Exiting Program and cleanup stuff")
        cam.release()
        cv2.destroyAllWindows()
        cursor1 = conn.cursor()
        cursor1.execute("select * from register where uname='"+str(id)+"'")
        data2 = cursor1.fetchone()
        if data2 is None:
            return "Unknown User"
        else:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor = conn.cursor()
            cursor.execute("select * from candidate where area='"+cname+"'")
            data3 = cursor.fetchall()



            return render_template("user.html", data=data3)
@app.route("/user")
def user1():

        uid = session['uid']
        cid = request.args.get('cid')

        str1 = str(uid) + str(cid)
        result = hashlib.sha1(str1.encode())

        # printing the equivalent hexadecimal value.
        print("The hexadecimal equivalent of SHA1 is : ")
        print(result.hexdigest())
        b = result.hexdigest()
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
        cursor = conn.cursor()
        cursor.execute("select * from result");
        data = cursor.fetchone()
        print(data)
        if data is None:
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO result VALUES ('','" + str(uid) + "','" + str(cid) + "','0','" + str(b) + "')")
            conn.commit()
            conn.close()
            conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor1 = conn1.cursor()
            cursor1.execute("update register set status='2' where id='"+ str(uid) + "' ")
            conn1.commit()
            conn1.close()
            conn2 = mysql.connector.connect(user='root', password='', host='localhost', database='evote')
            cursor2 = conn2.cursor()
            cursor2.execute("select * from candidate where id='" + str(cid) + "'")
            evote = cursor2.fetchone()
            print(evote)
            e1=evo