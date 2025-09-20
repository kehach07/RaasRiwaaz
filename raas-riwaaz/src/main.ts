// import './assets/main.css'
import './assets/style/index.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'
import Toolbar from 'primevue/toolbar';
import "tailwindcss";
import "bootstrap"
import "bootstrap/dist/css/bootstrap.min.css"
import PrimeVue, { defaultOptions } from 'primevue/config';
// import 'primevue/resources/themes/aura-light-green/theme.css'
import Card from 'primevue/card'
import DataTable from 'primevue/datatable'
import Dialog from 'primevue/dialog';
import Vue3EasyDataTable from 'vue3-easy-data-table';
import 'vue3-easy-data-table/dist/style.css';
import Aura from '@primeuix/themes/aura';
// Import AG Grid Vue component
import { AgGridVue } from 'ag-grid-vue3'

import 'ag-grid-community/styles/ag-grid.css'
import 'ag-grid-community/styles/ag-theme-alpine.css'
import '@fortawesome/fontawesome-free/css/all.min.css'

import { library } from '@fortawesome/fontawesome-svg-core'
import { fas } from '@fortawesome/free-solid-svg-icons'
import { far } from '@fortawesome/free-regular-svg-icons'
import { FontAwesomeIcon } from '@fortawesome/vue-fontawesome'
import { AllCommunityModule, ModuleRegistry } from 'ag-grid-community';
import { CsvExportModule } from "@ag-grid-community/csv-export";
ModuleRegistry.registerModules([AllCommunityModule,CsvExportModule]);
import { provideGlobalGridOptions } from 'ag-grid-community';
import Dropdown from 'primevue/dropdown';
// Mark all grids as using legacy themes
provideGlobalGridOptions({ theme: "legacy" });
library.add(fas, far)
import 'sweetalert2/src/sweetalert2.scss';
const app = createApp(App)
const pinia = createPinia() // ✅ Store pinia instance
app.component('AgGridVue', AgGridVue)
app.provide('agGridOptions', {
  theme: 'legacy',
})
app.use(pinia)
app.use(router)
app.use(PrimeVue);
app.component('Toolbar',Toolbar);
app.component('EasyDataTable', Vue3EasyDataTable);
app.component('Card', Card)
app.component('DataTable', DataTable)
app.component('Dialog', Dialog)
app.component('Dropdown',Dropdown)
app.component('font-awesome-icon', FontAwesomeIcon)
app.mount('#app')

export { pinia } // ✅ Export pinia for outside usage
