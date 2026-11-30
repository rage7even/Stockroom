import { Component, inject, signal } from "@angular/core";
import { RouterOutlet, RouterLink, RouterLinkActive, Router } from "@angular/router";
import { DatePipe } from "@angular/common";
import { Store } from "./store";
import { effect } from "@angular/core";
import { Icon } from "./icon";
import { Auth } from "./auth";
import { Notifications } from "./notifications";
import { ThemeToggle } from "./theme-toggle";
import { Language, LanguageSelect } from "./language";
@Component({
  selector: "app-root",
  standalone: true,
  imports: [RouterOutlet, RouterLink, RouterLinkActive, DatePipe, Icon, Auth, Notifications, ThemeToggle, LanguageSelect],
  templateUrl: "./app.html",
})
export class App {
  readonly label = inject(Language).label;
  readonly message = inject(Language).message;
  readonly locale = inject(Language).locale;
  s = inject(Store);
  router = inject(Router);
  readonly t = inject(Language).translate;
  mobile = signal(false);
  today = new Date();
  navigation = [
    { path: "/staff", label: "Staff & access", icon: "users", restricted: true },
    { path: "/counts", label: "Stock counts", icon: "scan", restricted: true },
    { path: "/", label: "Overview", icon: "grid", restricted: false },
    { path: "/products", label: "Products", icon: "box", restricted: false },
    { path: "/cart", label: "Cart", icon: "cart", restricted: false },
    { path: "/orders", label: "Orders", icon: "orders", restricted: false },
    { path: "/suppliers", label: "Suppliers", icon: "users", restricted: true },
    { path: "/purchases", label: "Purchase orders", icon: "orders", restricted: true },
    { path: "/chat", label: "Messages", icon: "message", restricted: false },
    { path: "/purchase-receiving", label: "Purchase receiving", icon: "scan", restricted: true },
    {
      path: "/receiving",
      label: "Receiving",
      icon: "receive",
      restricted: true,
    },
    { path: "/returns", label: "Returns & defects", icon: "return", restricted: true },
    {
      path: "/history",
      label: "Stock history",
      icon: "history",
      restricted: true,
    },
    {
      path: "/customers",
      label: "Customers",
      icon: "users",
      restricted: false,
    },
    { path: "/data", label: "Import / export", icon: "download", restricted: true },
    { path: "/issues", label: "Report issue", icon: "alert", restricted: false },
  ];
  async refresh(){try{await this.s.refresh();}catch(e){this.s.error.set((e as Error).message);}}
  constructor() {
    effect(() => {
      const path = this.router.url.split("?")[0];
      if (this.s.supplier() && !["/chat", "/profile"].includes(path)) {
        void this.router.navigateByUrl("/chat");
      }
      if (this.s.support() && !["/issues", "/profile", "/chat"].includes(path)) {
        void this.router.navigateByUrl("/issues");
      }
    });
    void this.s.initialize();
  }
}
