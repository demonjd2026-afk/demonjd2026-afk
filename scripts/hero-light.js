// The light behind the name: a mesh gradient seen through ribbed glass, using @paper-design/shaders.
// Bundle with esbuild, load in a page with two 900x460 boxes (#a, #b), then save shot(f) for
// f = 31800 + 2300 * (1 - cos(pi * i / 36)), i = 0..36, and pass that folder to hero.py.
import * as S from '@paper-design/shaders';
const v=S.getShaderColorFromString, sz=(s=1,x=0,y=0,r=0)=>({u_fit:S.ShaderFitOptions.cover,u_scale:s,u_rotation:r,u_originX:.5,u_originY:.5,u_offsetX:x,u_offsetY:y,u_worldWidth:0,u_worldHeight:0}), keep={preserveDrawingBuffer:true};
const C=['#04060f','#1238ff','#2fd9ff','#d6fff2','#050a24','#0a24b8'];
const a=document.getElementById('a'), b=document.getElementById('b');
const m=new S.ShaderMount(a,S.meshGradientFragmentShader,{...sz(1),u_colors:C.map(v),u_colorsCount:C.length,u_distortion:1,u_swirl:.55,u_grainMixer:0,u_grainOverlay:0},keep,0,0,2);
let g; const raf=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
window.shot=async f=>{ m.setFrame(f); await raf(); const im=new Image(); im.src=a.querySelector('canvas').toDataURL(); await im.decode();
 const u={...sz(1),u_image:im,u_colorBack:v('#00000000'),u_colorShadow:v('#00020c'),u_colorHighlight:v('#ffffff'),u_shadows:.32,u_size:.6,u_angle:0,u_distortion:.62,u_shift:0,u_blur:0,u_edges:.1,u_marginLeft:0,u_marginRight:0,u_marginTop:0,u_marginBottom:0,u_stretch:0,u_distortionShape:S.GlassDistortionShapes.prism,u_highlights:.14,u_shape:S.GlassGridShapes.lines,u_grainMixer:0,u_grainOverlay:.02};
 if(!g) g=new S.ShaderMount(b,S.flutedGlassFragmentShader,u,keep,0,0,2,undefined,['u_image']); else g.setUniforms({u_image:im}); await raf(); return b.querySelector('canvas').toDataURL('image/png'); };
document.title='ready';
