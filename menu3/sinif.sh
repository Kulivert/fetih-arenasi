Q='const w=(e,d)=>d>5||!e?"":[...e.children].map(c=>"\n"+" ".repeat(d)+c.tagName+"."+[...c.classList].join(".")+(c.children.length?"":" "+c.textContent.slice(0,16))+w(c,d+1)).join("");return w(document.querySelector("#menu>.mb"),0)'
echo "$Q"
