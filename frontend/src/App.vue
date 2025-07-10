<template>
  <div>
    <div title="Alert!" style="display: none;">
      <p>{{ dialogBox }}</p>
    </div>
    <router-view/>
  </div>
  <AppFooter/>
</template>
<script>
import AppFooter from './components/AppFooter.vue';

/* global $ */
export default{
  components:{AppFooter},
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
  font-family: 'Inter', sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  


}
h1, h2, h3, h4, h5, h6 {
  font-family: 'Montserrat', sans-serif;
  font-weight: 700;
}


</style>
