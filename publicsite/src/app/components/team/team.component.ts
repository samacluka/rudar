import { Component, ElementRef, HostListener, ViewChild } from '@angular/core';
import { isScrolled } from '../../utils/scrolleffect';

@Component({
  selector: 'app-team',
  standalone: true,
  imports: [],
  templateUrl: './team.component.html',
  styleUrl: './team.component.scss'
})
export class TeamComponent {

  teamMembers: any[] = [
    {firstName: "Max", lastName: "Hajdecki", imgUrl: "/assets/imgs/profiles/maxhajdecki.jpg", title: "CEO", linkedin: "https://www.linkedin.com/in/max-hajdecki/"},
    {firstName: "Luka", lastName: "Samac", imgUrl: "/assets/imgs/profiles/lukasamac.jpg", title: "CTO", linkedin: "https://www.linkedin.com/in/luka-samac/"},
    {firstName: "Justin", lastName: "Ballaro", imgUrl: "/assets/imgs/profiles/justinballaro.jpg", title: "CFO", linkedin: "https://www.linkedin.com/in/justinballaro/"},
    {firstName: "Ana", lastName: "Dodig", imgUrl: "/assets/imgs/profiles/anadodig.jpg", title: "CAIO", linkedin: "https://www.linkedin.com/in/ana-dodig/"},
    {firstName: "Lena", lastName: "Janic", imgUrl: "/assets/imgs/profiles/lenajanic.jpg", title: "CMO", linkedin: "https://www.linkedin.com/in/janiclena/"}
  ];

  contentVisible: boolean = false;
  @ViewChild('content') content!: ElementRef;

  @HostListener('window:scroll', [])
  onWindowScroll() {
    this.contentVisible = isScrolled(this.contentVisible, this.content);
  }

}
