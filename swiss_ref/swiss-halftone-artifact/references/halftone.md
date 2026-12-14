# Halftone: растровое пятно как обязательный фон

Назначение: ретро-газетная нотка внутри строгого швейцарского дизайна. Это фон, не иллюстрация: он лежит под текстом и кнопками, не двигает их и не спорит с ними.

## Правила
- Мелкие точки (шаг 6 px, радиус до 0,34 шага), светлые (`--mute` с alpha 0,4), никаких тяжёлых тёмных масс.
- Неправильная форма с неравномерным градиентом плотности (шум), не круг и не прямоугольник. Размер крупный: на всю ширину блока и в высоту несколько элементов.
- Пятно уходит под правый край панели (`width:calc(100% + 16px)`), чтобы не было видимого поля, как будто лист заходит под край.
- Левая панель: пятно вверху, под введением и главными кнопками. Правая панель: ниже, за показателями и графиками.
- Текст поверх пятна использует `--sub` (темнее в светлой теме, светлее в тёмной). Кнопки остаются прозрачными, красная кнопка закрывает пятно.
- Пятно перерисовывается при смене темы, языка, размера. Рисовать только в видимой панели.
- Допустимые вариации в больших декоративных элементах (как у сайтов UNSEEN): шестиугольники вместо кругов, силуэты предметов, набранные точками (беспилотные такси). В интерфейсе оставлять простое пятно.

## HTML и CSS
```html
<div class="top"><canvas class="bgd" id="d1"></canvas> ...текст, кнопки... </div>
```
```css
.top{position:relative;display:flex;flex-direction:column;gap:12px}
.top>*{position:relative}
.top>canvas.bgd{position:absolute;left:0;top:0;width:calc(100% + 16px);height:100%;pointer-events:none;z-index:0}
.top .sub{color:var(--sub)}
```

## JS
```js
const vh=(x,y)=>{const h=Math.sin(x*127.1+y*311.7)*43758.5453;return h-Math.floor(h)};
function vnz(x,y){const i=Math.floor(x),j=Math.floor(y),fx=x-i,fy=y-j,u=fx*fx*(3-2*fx),v=fy*fy*(3-2*fy);
 return(vh(i,j)*(1-u)+vh(i+1,j)*u)*(1-v)+(vh(i,j+1)*(1-u)+vh(i+1,j+1)*u)*v}
function prep(c,h){const d=devicePixelRatio||1,w=c.clientWidth||300;c.width=Math.round(w*d);c.height=Math.round(h*d);
 const g=c.getContext('2d');g.setTransform(d,0,0,d,0,0);return[g,w]}
function dots(c,seed){const h=c.clientHeight||200,[g,w]=prep(c,h),st=6;g.fillStyle=PAL.mute;g.globalAlpha=.4;
 for(let r=0,y=st/2;y<h;y+=st*.866,r++)for(let x=(r%2)*st/2+st/2;x<w;x+=st){        // гексагональная сетка
  const nz=vnz(x*.02+seed,y*.02+seed*2)*.6+vnz(x*.06+seed,y*.06)*.4,                 // два октава шума
   e=(x/w)*1.1-.15-Math.abs(y/h-.5)*.5,                                              // плотнее справа, у середины
   v=Math.max(0,Math.min(1,(e+nz*.7-.45)*1.6));                                      // 0..1 размер точки
  if(v<.1)continue;g.beginPath();g.arc(x,y,st*.34*v,0,7);g.fill()}g.globalAlpha=1}
```
Параметры: `seed` разный для разных панелей; сместить пятно влево или вниз можно, поменяв `e`. Вызывать из общей функции перерисовки (`drawAll`) только для открытых панелей.
