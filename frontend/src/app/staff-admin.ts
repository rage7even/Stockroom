import { Component, computed, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DatePipe, JsonPipe } from '@angular/common';
import { Store } from './store';
import { Language } from './language';

interface Account { id:number; login:string; full_name:string; role:string; is_active:boolean; shop_id:number|null; supplier_id:number|null; version:number; }
interface Audit { id:number; actor:string; action:string; target:string; reason:string; created_at:string; before:unknown; after:unknown; }
@Component({standalone:true, imports:[FormsModule,DatePipe,JsonPipe], templateUrl:'./staff-admin.html'})
export class StaffAdmin {
  s=inject(Store); t=inject(Language).translate; label=inject(Language).label;
  rows=signal<Account[]>([]); events=signal<Audit[]>([]); suppliers=signal<{id:number;name:string}[]>([]);
  busy=signal(false); error=signal(''); query=signal(''); editing=signal(false); next=signal<number|null>(null);
  selected:number|null=null;
  form={login:'',full_name:'',role:'manager',is_active:true,shop_id:null as number|null,supplier_id:null as number|null,version:0,password:'',reason:''};
  filtered=computed(()=>this.rows().filter(r=>(r.login+' '+r.full_name+' '+r.role).toLowerCase().includes(this.query().toLowerCase())));
  constructor(){if(this.s.user()?.role==='admin')void this.load();}
  async load(){
    this.busy.set(true);this.error.set('');
    try{
      this.rows.set(await this.s.request<Account[]>('/staff'));
      this.suppliers.set(await this.s.request<{id:number;name:string}[]>('/suppliers'));
      await this.audit();
    }catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
  async audit(more=false){
    try{const data=await this.s.request<{items:Audit[];next:number|null}>('/audit'+(more?'?before='+this.next():''));
      this.events.set(more?[...this.events(),...data.items]:data.items);this.next.set(data.next);
    }catch(e){this.error.set((e as Error).message);}
  }
  edit(row?:Account){
    this.selected=row?.id??null;
    this.form={login:row?.login??'',full_name:row?.full_name??'',role:row?.role??'manager',is_active:row?.is_active??true,
      shop_id:row?.shop_id??null,supplier_id:row?.supplier_id??null,version:row?.version??0,password:'',reason:''};
    this.error.set('');this.editing.set(true);
  }
  roleChanged(){if(this.form.role!=='sales')this.form.shop_id=null;if(this.form.role!=='supplier')this.form.supplier_id=null;}
  async save(){
    if(this.busy())return;this.busy.set(true);this.error.set('');
    const {password,...fields}=this.form;
    try{
      await this.s.request(this.selected?'/staff/'+this.selected:'/staff',this.selected?'PUT':'POST', {...fields,...(password?{password}:{})});
      this.editing.set(false);this.form.password='';this.s.notify('Account saved');
      await this.load();
    }catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
}
