import { Component, OnInit } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { StaticService } from './services/static.service';
import { Subscription } from 'rxjs';
import { HttpService } from './services/http.service';
import { SystemSettings } from './models';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss',
  standalone: true,
  imports: [RouterOutlet]
})
export class AppComponent implements OnInit {
  title = 'Mission Controler';

  private httpGetSystemSettingsSubscription: Subscription;

  constructor(private staticService: StaticService, private httpService: HttpService){}

  ngOnInit(): void {
      this.httpGetSystemSettingsSubscription = this.httpService.getSystemSettings().subscribe((SystemSettings: SystemSettings) => {
        this.staticService.setSystemSettings(SystemSettings);
      });
  }

  ngOnDestroy(): void {
    if(this.httpGetSystemSettingsSubscription) this.httpGetSystemSettingsSubscription.unsubscribe();
  }

}
