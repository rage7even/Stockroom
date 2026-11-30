import { Language } from "./language";
import { Component, inject, signal, computed } from "@angular/core";
import { FormsModule } from "@angular/forms";
import { DatePipe } from "@angular/common";
import { Store, Movement } from "./store";
import { Icon } from "./icon";

@Component({
  standalone: true,
  imports: [FormsModule, DatePipe, Icon],
  templateUrl: "./history.html",
})
export class History {
  readonly t = inject(Language).translate;
  readonly label = inject(Language).label;
  readonly locale = inject(Language).locale;
  s = inject(Store);
  query = signal("");
  type = signal("all");
  since = '';
  until = '';
  rows = signal<Movement[]>([]);
  next = signal<number|null>(null);
  busy = signal(false);
  error = signal('');
  private applied = '';
  constructor(){if(this.s.warehouse())void this.load();}
  params(){
    const params = new URLSearchParams();
    if(this.query())params.set('q',this.query());
    if(this.type()!=='all')params.set('type',this.type());
    if(this.since)params.set('since',this.since);
    if(this.until)params.set('until',this.until);
    return params.toString();
  }
  async load(more=false){
    if(this.busy())return;this.busy.set(true);this.error.set('');
    const query=more?this.applied:this.params();
    try{
      const result=await this.s.request<{items:Movement[];next:number|null}>('/movement-report?'+query+(more?'&before='+this.next():''));
      this.applied=query;this.rows.set(more?[...this.rows(),...result.items]:result.items);this.next.set(result.next);
    }catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
  async exportCsv(){
    if(this.busy())return;this.busy.set(true);this.error.set('');
    try{
      const response=await fetch('/api/movement-report?'+this.params()+'&export=csv',{credentials:'same-origin'});
      if(!response.ok){const data=await response.json();throw new Error(JSON.stringify(data));}
      const url=URL.createObjectURL(await response.blob());const link=document.createElement('a');link.href=url;link.download='stockroom-movements.csv';link.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
    }catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
  types = [
    "delivery_in",
    "reserve",
    "release",
    "sale",
    "correction",
    "write_off",
    "store_return",
    "purchase_receipt",
  ];
  filtered = computed(() => this.rows());

}
