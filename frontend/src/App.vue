<template>
  <div>
    <div title="Alert!" style="display: none;">
      <p>{{ dialogBox }}</p>
    </div>
    <router-view/>
  </div>
 
</template>
<script>
/* global $ */
export default{
  
  methods:{
    dialogBox(msg) {
       $("<div></div>").html(`<p>${msg}</p>`).dialog({
      title: "Alert!",
      modal: true,
      buttons: {
        OK: function () {
          $(this).dialog("close");
        }
      }
    });
    }
  }
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
}


</style>
