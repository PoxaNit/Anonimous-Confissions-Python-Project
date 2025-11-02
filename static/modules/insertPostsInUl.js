import seePostDetails from "./seePostDetails.js";

 const insertPostsInUl = (
   posts_ul, // The UL element where the posts will be showed
   data      // The posts array
 ) => {


     let ul_items = [];


     data.forEach(post => {

         const post_title   = post[1];
         const post_content = post[2];
         const li           = document.createElement("li");


         li.textContent     = post_content; // The content of post
         li.addEventListener("click", () => seePostDetails(post_title, post_content));


         ul_items.push(li);

     });



     ul_items.forEach(item => posts_ul.appendChild(item));


 }

 export default insertPostsInUl;
