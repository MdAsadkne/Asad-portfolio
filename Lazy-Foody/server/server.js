const express=require("express"),cors=require("cors");
const app=express();app.use(cors());app.use(express.json());
const menu=[{id:1,name:"Veg Burger",price:79},{id:2,name:"Paneer Wrap",price:119},{id:3,name:"Masala Dosa",price:99},{id:4,name:"Cold Coffee",price:69}];
const orders=[];
app.get("/api/health",(_,r)=>r.json({status:"ok"}));
app.get("/api/menu",(_,r)=>r.json(menu));
app.post("/api/orders",(q,r)=>{
 const {customer,items}=q.body||{};
 if(!customer||!Array.isArray(items)||!items.length)return r.status(400).json({error:"Customer and items are required"});
 const lines=items.map(({id,quantity})=>{const p=menu.find(x=>x.id===Number(id));return p&&Number.isInteger(quantity)&&quantity>0?{...p,quantity,lineTotal:p.price*quantity}:null});
 if(lines.some(x=>!x))return r.status(400).json({error:"Invalid item or quantity"});
 const order={id:orders.length+1,customer:String(customer).trim(),items:lines,total:lines.reduce((s,x)=>s+x.lineTotal,0),status:"Received",createdAt:new Date().toISOString()};
 orders.push(order);r.status(201).json(order);
});
app.get("/api/orders",(_,r)=>r.json(orders));
app.listen(process.env.PORT||4000,()=>console.log("Lazy Foody API on port 4000"));