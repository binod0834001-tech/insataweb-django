const videos = document.querySelectorAll("video");
const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.play();
        } else {
            entry.target.pause();
        }
    });
}, { threshold: 0.7 });

videos.forEach(video => observer.observe(video));

let liked = false;
let likes = 0;

function toggleLike() {
    const icon = document.getElementById('LikeIcon');
    const count = document.getElementById('LikeCount');
    if (!liked) {
        liked = true;
        likes++;
        icon.innerHTML = '❤️';
    } else {
        liked = false;
        likes--;
        icon.innerHTML = '🤍';
    }
    count.innerHTML = likes;
}

function triggerDoubleTapLike(e) {
    const reel = e.currentTarget;
    const heart = reel.querySelector('.double-tap-heart');
    
    if (!liked) {
        toggleLike();
    }

    heart.classList.add('animate');
    setTimeout(() => {
        heart.classList.remove('animate');
    }, 800);
}
const share=document.getElementById("shareSheet");

function openShare(){
share.classList.add("show");
}

function closeShare(){
share.classList.remove("show");
}

function toggleSave(){

const icon=document.getElementById("saveIcon");

if(icon.innerHTML=="🔖"){
icon.innerHTML="✅";
}else{
icon.innerHTML="🔖";
}

}

function toggleFollow(){

const btn=document.getElementById("followBtn");

if(btn.innerHTML=="Follow"){
btn.innerHTML="Following";
}else{
btn.innerHTML="Follow";
}

}
let saved=false;

function toggleSave(){

const txt=document.getElementById("saveText");

saved=!saved;

txt.innerHTML=saved?"Saved":"Save";

}

let liked=false;
let totalLikes=12500;

function toggleLike(){

const like=document.getElementById("likes");

if(!liked){

liked=true;

totalLikes++;

}else{

liked=false;

totalLikes--;

}

like.innerHTML=(totalLikes/1000).toFixed(1)+"K";

}
