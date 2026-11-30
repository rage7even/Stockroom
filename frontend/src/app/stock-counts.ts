import { Component, inject, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { DatePipe } from '@angular/common';
import { Store } from './store';
import { Language } from './language';
import { newRequestId } from './request-id';
interface Count {id:string;sku:string;product_name:string;expected_qty:number;counted_qty:number;difference:number;status:string;reason:string;created_by:number;created_by_name:string;reviewed_by_name:string|null;review_note:string;created_at:string;}
interface Snapshot {sku:string;expected_qty:number;movement_id:number;}
@Component({standalone:true, imports:[FormsModule,DatePipe],templateUrl:'./stock-counts.html'})
export class StockCounts {
  s=inject(Store);t=inject(Language).translate;rows=signal<Count[]>([]);busy=signal(false);error=signal('');snapshot=signal<Snapshot|null>(null);
  sku='';counted:number|null=null;reason='';reviewNote='';requestId=newRequestId();
  constructor(){if(this.s.warehouse())void this.load();}
  async load(){try{this.rows.set(await this.s.request<Count[]>('/counts'));}catch(e){this.error.set((e as Error).message);}}
  async begin(){
    if(this.busy()||!this.sku)return;this.busy.set(true);this.error.set('');this.snapshot.set(null);
    try{this.snapshot.set(await this.s.request<Snapshot>('/counts/snapshot/'+encodeURIComponent(this.sku)));this.counted=null;this.reason='';this.requestId=newRequestId();}
    catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
  async submit(){
    if(this.busy()||!this.snapshot())return;this.busy.set(true);this.error.set('');
    try{await this.s.request('/counts','POST',{...this.snapshot(),request_id:this.requestId,counted_qty:this.counted,reason:this.reason});
      this.snapshot.set(null);await this.load();this.s.notify('Count submitted for review');}
    catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
  async review(row:Count,status:string){
    if(this.busy()||this.reviewNote.trim().length<3)return;this.busy.set(true);this.error.set('');
    try{await this.s.request('/counts/'+row.id+'/review','POST',{status,note:this.reviewNote});this.reviewNote='';await this.load();await this.s.refresh();}
    catch(e){this.error.set((e as Error).message);}finally{this.busy.set(false);}
  }
}
