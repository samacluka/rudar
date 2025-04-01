import { Component, ElementRef, HostListener, QueryList, ViewChild, ViewChildren } from '@angular/core';
import { HomeComponent } from './components/home/home.component';
import { AboutComponent } from './components/about/about.component';
import { SolutionComponent } from './components/solution/solution.component';
import { ContactComponent } from './components/contact/contact.component';
import { TeamComponent } from './components/team/team.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [HomeComponent, AboutComponent, SolutionComponent, ContactComponent, TeamComponent],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss'
})
export class AppComponent {
  title = 'rudar';

  @ViewChild('hamburger') hamburger!: ElementRef;
  @ViewChild('nav') nav!: ElementRef;
  @ViewChildren('localLink', { read: ElementRef }) localLinks!: QueryList<ElementRef>;

  navOpen: boolean = false;
  toggleMenu(){ 
    this.navOpen = !this.navOpen; 
  }

  closeNav(){
    this.navOpen = false;
  }

  @HostListener('document:click', ['$event'])
  onClick(event: MouseEvent) {
    if(!this.navOpen) return;
    const clickedInside = this.nav.nativeElement.contains(event.target);
    const isHamburger = this.hamburger.nativeElement.contains(event.target);
    const isLink = this.localLinks.some(link => link.nativeElement.contains(event.target));
    if (!clickedInside && !isHamburger || isLink) {
      this.closeNav();
    }
  }
}
