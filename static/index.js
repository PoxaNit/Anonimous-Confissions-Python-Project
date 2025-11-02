import fetchPosts       from "./modules/fetchPosts.js";
import insertPostsInUl  from "./modules/insertPostsInUl.js";
import submitPost       from "./modules/submitPost.js";
import deleteUlItems    from "./modules/deleteUlItems.js";
import closePostDetails from "./modules/closePostDetails.js";

 const posts_ul                          = document.getElementById("posts_ul");
 const submit_button                     = document.getElementById("submit_button");
 const post_textarea                     = document.getElementById("post_textarea");
 const post_title_input                  = document.getElementById("post_title_input");
 const button_to_close_post_details_area = document.getElementById("button_to_close_post_details_area");

 button_to_close_post_details_area.addEventListener("click", () => {

     closePostDetails();

 });


 submit_button.addEventListener("click", async function (e) {

     e.preventDefault();

     if (!post_textarea.value || !post_title_input.value) return null;

     const response = await submitPost(post_title_input.value, post_textarea.value);

     const posts = response.data.posts;

     const lastPost = [ // The insertPostsInUl function expects a array of posts
       posts[posts.length - 1]
     ];

     insertPostsInUl(posts_ul, lastPost);

     post_textarea.value = "";
     post_title_input.value = "";

 });


 async function showData () {

     const response = await fetchPosts();

     insertPostsInUl(posts_ul, response.data.posts);

 }



 showData();
