import { Component, ViewChild, HostListener, ElementRef} from '@angular/core';
import { isScrolled } from '../../utils/scrolleffect';

@Component({
  selector: 'app-about',
  standalone: true,
  imports: [],
  templateUrl: './about.component.html',
  styleUrl: './about.component.scss'
})
export class AboutComponent {
  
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
