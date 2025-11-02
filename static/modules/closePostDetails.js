
 function closePostDetails () {

     const post_details_area         = document.getElementById("post_details_area");
     const post_form                 = document.getElementById("post_form");
     const posts_ul                  = document.getElementById("posts_ul");

     post_details_area.style.display = "none";
     posts_ul.style.display          = "block";
     post_form.style.display         = "block";


 }

 export default closePostDetails;
