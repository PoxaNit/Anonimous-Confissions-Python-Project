
 async function deleteUlItems (ul) {

     const items = ul.children;

     for (const item of items) item.remove();

 }

 export default deleteUlItems;
