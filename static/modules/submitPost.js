
 const submitPost = async (postTitle, postContent) => {

     const request_method = "POST";

     const request_headers = {
       Accept: "application/json",
       "Content-Type": "application/json"
     };

     const request_body = JSON.stringify({
       title: postTitle,
       content: postContent
     });



     const options = {
       method: request_method,
       headers: request_headers,
       body: request_body
     }

     const response = await fetch("/posts", options);

     const json = await response.json();

     return json;

 }

 export default submitPost;
