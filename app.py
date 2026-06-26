from flask import Flask, render_template_string, send_from_directory
import os

app = Flask(__name__)

IMAGE_FOLDER = os.path.join(os.path.expanduser("~"), "Desktop", "python")

@app.route("/images/<filename>")
def images(filename):
    return send_from_directory(IMAGE_FOLDER, filename)


HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Birthday Surprise</title>

<style>
*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Segoe UI,sans-serif;
}

body{
background:linear-gradient(135deg,#1b1038,#ff4fa3,#f7c55a);
color:white;
overflow-x:hidden;
}

section{
min-height:100vh;
padding:40px 20px;
display:flex;
flex-direction:column;
justify-content:center;
align-items:center;
}

.glass{
background:rgba(255,255,255,.12);
backdrop-filter:blur(12px);
padding:25px;
border-radius:25px;
border:1px solid rgba(255,255,255,.2);
}

h1,h2{
text-align:center;
}

.btn{
padding:14px 28px;
border:none;
border-radius:40px;
background:gold;
cursor:pointer;
font-size:18px;
}

#enterScreen{
position:fixed;
inset:0;
z-index:999;
background:#12071f;
display:flex;
flex-direction:column;
justify-content:center;
align-items:center;
gap:20px;
}

#countdown{
display:flex;
gap:15px;
flex-wrap:wrap;
justify-content:center;
}

.box{
padding:20px;
border-radius:20px;
background:rgba(255,255,255,.15);
min-width:100px;
text-align:center;
}

.num{
font-size:40px;
font-weight:bold;
}

.gift{
font-size:120px;
cursor:pointer;
transition:.5s;
}

.gift.open{
transform:rotate(15deg) scale(1.2);
}

#giftMessage{
display:none;
margin-top:20px;
}

.cards{
display:grid;
grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
gap:20px;
width:100%;
max-width:1000px;
}

.card{
height:160px;
position:relative;
border-radius:20px;
overflow:hidden;
background:white;
color:#ff4081;
}

.msg{
position:absolute;
inset:0;
display:flex;
align-items:center;
justify-content:center;
padding:20px;
text-align:center;
font-weight:bold;
}

.cover{
position:absolute;
inset:0;
background:linear-gradient(45deg,gold,#d4af37);
cursor:pointer;
}

.timeline{
max-width:900px;
width:100%;
}

.memory{
margin:40px 0;
}

.memory img{
width:100%;
border-radius:20px;
}

.envelope{
font-size:120px;
cursor:pointer;
}

#letter{
display:none;
max-width:700px;
}

.finale{
display:none;
text-align:center;
}

.particle{
position:fixed;
top:-20px;
animation:fall linear forwards;
}

@keyframes fall{
to{
transform:translateY(110vh);
}
}
</style>

</head>

<body>

<div id="enterScreen">
<h1>⚠️ Warning ⚠️</h1>

<p style="font-size:22px;text-align:center;">
Only one overthinker is allowed to enter this website.
<br><br>
If you are someone else, kindly leave. 😌
</p>
<button class="btn" onclick="startSite()">Enter</button>
</div>

<section>
<div class="glass">
<h1>⏳ Countdown To 27 July</h1>

<div id="countdown">

<div class="box">
<div class="num" id="d">0</div>
Days
</div>

<div class="box">
<div class="num" id="h">0</div>
Hours
</div>

<div class="box">
<div class="num" id="m">0</div>
Minutes
</div>

<div class="box">
<div class="num" id="s">0</div>
Seconds
</div>

</div>
</div>
</section>

<section>
<h2>🎁 Click The Gift</h2>

<div class="gift" onclick="openGift(this)">
🎁
</div>

<div id="giftMessage" class="glass">
<h2>Happy Birthday Overthinker 🎂</h2>
<p>
From Aryan .
May your smile never fade.
</p>
</div>
</section>

<section>
<h2>🎫 Scratch Cards</h2>

<div class="cards">

<div class="card">
<div class="msg">You are an amazing friend ❤️</div>
<div class="cover" onclick="this.style.display='none'"></div>
</div>

<div class="card">
<div class="msg">May your dreams come true ✨</div>
<div class="cover" onclick="this.style.display='none'"></div>
</div>

<div class="card">
<div class="msg">Never stop smiling 😊</div>
<div class="cover" onclick="this.style.display='none'"></div>
</div>

<div class="card">
<div class="msg">Success and happiness always 🎉</div>
<div class="cover" onclick="this.style.display='none'"></div>
</div>

</div>
</section>

<section>
<h2>📸 Memory Timeline</h2>

<div class="timeline">

<div class="memory">
    <img src="{{ url_for('static', filename='image1.png') }}">
    <p>Memory 1</p>
</div>

<div class="memory">
    <img src="{{ url_for('static', filename='image2.png') }}">
    <p>Memory 2</p>
</div>

<div class="memory">
    <img src="{{ url_for('static', filename='image3.png') }}">
    <p>Memory 3</p>
</div>

<div class="memory">
    <img src="{{ url_for('static', filename='image4.png') }}">
    <p>Memory 4</p>
</div>

<div class="memory">
    <img src="{{ url_for('static', filename='image5.png') }}">
    <p>Memory 5</p>
</div>

</div>
</section>

<section>

<h2>💌 Secret Letter</h2>

<div class="envelope"
onclick="document.getElementById('letter').style.display='block'">
✉️
</div>

<div id="letter" class="glass">

<h2>Dear Overthinker,</h2>

<p>
You are one of the most wonderful people in my life.
May your smile never fade,
your dreams come true,
and your happiness grow every day.

Happy Birthday ❤️

<br><br>

— Aryan
</p>

</div>

</section>

<section>

<div id="finale" class="finale glass">

<h1>🎆 HAPPY BIRTHDAY 🎂</h1>

<p>
You are one of the most wonderful people in my life.
</p>

</div>

</section>

<script>

function startSite(){
document.getElementById("enterScreen").style.display="none";
}

function openGift(el){
el.classList.add("open");
document.getElementById("giftMessage").style.display="block";
launchConfetti();
}

const target =
new Date("June 27, 2026 00:00:00").getTime();

setInterval(()=>{

let now = new Date().getTime();
let diff = target - now;

if(diff <= 0){
document.getElementById("finale").style.display="block";
launchConfetti();
return;
}

document.getElementById("d").innerText =
Math.floor(diff/86400000);

document.getElementById("h").innerText =
Math.floor((diff%86400000)/3600000);

document.getElementById("m").innerText =
Math.floor((diff%3600000)/60000);

document.getElementById("s").innerText =
Math.floor((diff%60000)/1000);

},1000);

function launchConfetti(){

for(let i=0;i<80;i++){

let p=document.createElement("div");

p.className="particle";

p.innerHTML=Math.random()>0.5?"❤️":"🎉";

p.style.left=Math.random()*100+"vw";

p.style.animationDuration=
(3+Math.random()*4)+"s";

document.body.appendChild(p);

setTimeout(()=>p.remove(),7000);
}
}

setInterval(()=>{

let p=document.createElement("div");

p.className="particle";

p.innerHTML="✨";

p.style.left=Math.random()*100+"vw";

p.style.animationDuration="8s";

document.body.appendChild(p);

setTimeout(()=>p.remove(),9000);

},500);

</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)