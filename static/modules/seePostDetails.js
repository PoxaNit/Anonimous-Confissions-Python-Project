
 function seePostDetails (title = "", content = "") {

     const post_details_area         = document.getElementById("post_details_area");
     const post_title_area           = document.getElementById("post_title_area");
     const post_content_area         = document.getElementById("post_content_area");
     const posts_ul                  = document.getElementById("posts_ul");
     const post_form                 = document.getElementById("post_form");

     post_title_area  .textContent   = title;
     post_content_area.textContent   = content;

     posts_ul .style        .display = "none";
     post_form.style        .display = "none";
     post_details_area.style.display = "block";

 }

 export default seePostDetails;
