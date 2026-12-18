const API = 'http://127.0.0.1:8000/api';
const $ = (id) => document.getElementById(id);
async function api(path, options={}) {
  const response = await fetch(API + path, {headers:{'Content-Type':'application/json'}, ...options});
  if (!response.ok) { let msg = `Request failed (${response.status})`; try { const body=await response.json(); msg=body.detail || msg; } catch {} throw new Error(msg); }
  if (response.status === 204) return null;
  return response.json();
}
async function loadCrops(search='') {
  const data = await api('/crops' + (search ? '?search='+encodeURIComponent(search) : ''));
  $('crops').replaceChildren();
  data.forEach(c => {
    const row=document.createElement('tr');
    [c.id, c.crop_name, c.farmer_name, c.quantity_kg, Number(c.price_per_kg).toFixed(2), c.location].forEach(() => {});
    const values=[c.crop_name, c.farmer_name, c.quantity_kg, '₹'+Number(c.price_per_kg).toFixed(2), c.location];
    values.forEach(v => {const td=document.createElement('td'); td.textContent=v; row.appendChild(td);});
    const td=document.createElement('td'); td.textContent='Listing ID: '+c.id; row.appendChild(td); $('crops').appendChild(row);
  });
}
$('cropForm').addEventListener('submit', async e => {
  e.preventDefault(); const data=Object.fromEntries(new FormData(e.target));
  data.quantity_kg=Number(data.quantity_kg); data.price_per_kg=Number(data.price_per_kg);
  try { const created=await api('/crops',{method:'POST',body:JSON.stringify(data)}); $('message').textContent=`Listing #${created.id} published successfully.`; e.target.reset(); await loadCrops(); }
  catch(err){$('message').textContent=err.message;}
});
$('searchForm').addEventListener('submit', async e=>{e.preventDefault();try{await loadCrops($('search').value.trim());}catch(err){alert(err.message);}});
$('refresh').addEventListener('click',async()=>{ $('search').value=''; try{await loadCrops();}catch(err){alert(err.message);}});
$('orderForm').addEventListener('submit',async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(e.target));d.crop_id=Number(d.crop_id);d.quantity_kg=Number(d.quantity_kg);try{const order=await api('/orders',{method:'POST',body:JSON.stringify(d)});alert(`Order #${order.id} created. Total: ₹${Number(order.total_price).toFixed(2)}`);e.target.reset();await loadCrops($('search').value.trim());}catch(err){alert(err.message);}});
loadCrops().catch(err=>{$('message').textContent='Could not connect to API: '+err.message;});
