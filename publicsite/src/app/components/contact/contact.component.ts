import { Component, ElementRef, HostListener, ViewChild } from '@angular/core';
import { isScrolled } from '../../utils/scrolleffect';

@Component({
  selector: 'app-contact',
  standalone: true,
  imports: [],
  templateUrl: './contact.component.html',
  styleUrl: './contact.component.scss'
})
export class ContactComponent {

  socials: any[] = [
    { svg: '/assets/imgs/icons/email.svg', url: 'mailto:luka.samac@rudar.ca' },
    { svg: '/assets/imgs/icons/twitter.svg', url: '#' },
    { svg: '/assets/imgs/icons/linkedin.svg', url: '#' }
  ]

  textVisible: boolean = false;
  imgVisible: boolean = false;
  
  @ViewChild('text') text!: ElementRef;
  @ViewChild('img') img!: ElementRef;

  @HostListener('window:scroll', [])
  onWindowScroll() {
    this.textVisible = isScrolled(this.textVisible, this.text);
    this.imgVisible = isScrolled(this.imgVisible, this.img);
  }

}
