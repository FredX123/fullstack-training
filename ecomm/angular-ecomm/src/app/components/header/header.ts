import { Component } from '@angular/core';

@Component({
  imports: [],
  selector: 'app-header',
  styles: ``,
  template: ` <p>{{ title }}</p> `,
})
export class Header {
  title = 'MyEcommerce App';
}