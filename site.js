(function(){var h=document.querySelector('.hd');function s(){if(h)h.classList.toggle('solid',window.scrollY>30)}s();addEventListener('scroll',s,{passive:true});
var b=document.getElementById('sticky'),r=document.querySelector('.hero,.page-h');if(b&&r&&'IntersectionObserver'in window){new IntersectionObserver(function(e){b.classList.toggle('show',!e[0].isIntersecting)}).observe(r)}})();
