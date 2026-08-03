
const input=document.getElementById("videoInput");
const preview=document.getElementById("preview");

input.onchange=function(){

const file=this.files[0];

if(file){

preview.src=URL.createObjectURL(file);

}

}

function uploadReel(){

alert("Firebase Upload Next Step");

}
const coverInput=document.getElementById("coverInput");
const coverPreview=document.getElementById("coverPreview");

coverInput.onchange=function(){

const file=this.files[0];

if(file){

coverPreview.src=URL.createObjectURL(file);

coverPreview.style.display="block";

}

}

function addEmoji(emoji){

const caption=document.getElementById("caption");

caption.value+=emoji;

}

function uploadReel(){

let bar=document.getElementById("uploadProgress");

let p=0;

let timer=setInterval(()=>{

p+=10;

bar.style.width=p+"%";

if(p>=100){

clearInterval(timer);

alert("✅ Reel Uploaded (UI Demo)");

}

},200);

}function saveDraft(){

const caption=document.getElementById("caption").value;

localStorage.setItem("draftCaption",caption);

alert("Draft Saved ✅");

}

window.onload=function(){

const draft=localStorage.getItem("draftCaption");

if(draft){

document.getElementById("caption").value=draft;

}

}
function addHash(tag){

const caption=document.getElementById("caption");

caption.value+=" "+tag;

}
function applyFilter(){

    const preview=document.getElementById("preview");
    const filter=document.getElementById("filterSelect").value;

    preview.style.filter=filter;

}

function addSticker(sticker){

    const caption=document.getElementById("caption");

    caption.value+=" "+sticker;

}
