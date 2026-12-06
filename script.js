// Simple tap-to-enlarge lightbox for gallery photos.
document.addEventListener('click',function(e){
  var b=e.target.closest('.zoom'); if(!b) return;
  var img=b.querySelector('img'); if(!img) return;
  var lb=document.createElement('div'); lb.className='lb'; lb.setAttribute('role','dialog'); lb.setAttribute('aria-label','Photo');
  var big=document.createElement('img'); big.src=img.getAttribute('data-full')||img.src; big.alt=img.alt;
  var x=document.createElement('button'); x.type='button'; x.setAttribute('aria-label','Close'); x.innerHTML='&times;';
  lb.appendChild(big); lb.appendChild(x); document.body.appendChild(lb);
  function close(){ if(lb.parentNode) lb.parentNode.removeChild(lb); document.removeEventListener('keydown',k); }
  function k(ev){ if(ev.key==='Escape') close(); }
  lb.addEventListener('click',close); document.addEventListener('keydown',k);
});
