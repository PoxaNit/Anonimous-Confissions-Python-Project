
 const fetchPosts = async () => {

     try {

         const options = {
           method: "GET",
           Accept: "application/json"
         };

         const response = await fetch("/posts", options);

         const json = await response.json();

         return json;

     } catch (error) {

         console.log(error)

         return error.message;

     }

 }

 export default fetchPosts;
