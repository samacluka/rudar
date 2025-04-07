import { Component, ViewChild, HostListener, ElementRef} from '@angular/core';
import { isScrolled } from '../../utils/scrolleffect';

@Component({
  selector: 'app-solution',
  standalone: true,
  imports: [],
  templateUrl: './solution.component.html',
  styleUrl: './solution.component.scss'
})
export class SolutionComponent {
  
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
