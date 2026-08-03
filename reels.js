const video=document.getElementById("video1");
const heart=document.getElementById("heart");

let lastTap=0;

video.addEventListener("click",function(){

    const now=Date.now();

    if(now-lastTap<300){

        heart.classList.add("show");

        setTimeout(()=>{
            heart.classList.remove("show");
        },800);

    }

    lastTap=now;

});

function likeReel(){
    alert("Liked ❤️");
}
const videos=document.querySelectorAll("video");

const observer=new IntersectionObserver((entries)=>{

entries.forEach(entry=>{

const video=entry.target;

if(entry.isIntersecting){

video.play();

}else{

video.pause();

}

});

},{
threshold:0.7
});

videos.forEach(video=>observer.observe(video));
let likes=120;

let saved=false;

function likeReel(){

likes++;

document.getElementById("likeCount").innerHTML=likes;

}

function saveReel(){

saved=!saved;

document.getElementById("saveText").innerHTML=saved?"Saved":"Save";

}

function followUser(){

const btn=document.getElementById("followBtn");

if(btn.innerHTML=="Follow"){

btn.innerHTML="Following";

}else{

btn.innerHTML="Follow";

}

}

const video=document.querySelector("video");

const bar=document.getElementById("progressBar");

video.addEventListener("timeupdate",()=>{

let p=(video.currentTime/video.duration)*100;

bar.style.width=p+"%";

});
