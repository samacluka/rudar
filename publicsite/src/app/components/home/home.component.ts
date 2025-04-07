import { Component } from '@angular/core';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [],
  templateUrl: './home.component.html',
  styleUrl: './home.component.scss'
})
export class HomeComponent {

  animateLogo: boolean = false;
  animateTagline: boolean = false;

  constructor() {}

  ngAfterViewInit() {
    setTimeout(() => this.animateLogo = true, 100);
    setTimeout(() => this.animateTagline = true, 200);
  }
}