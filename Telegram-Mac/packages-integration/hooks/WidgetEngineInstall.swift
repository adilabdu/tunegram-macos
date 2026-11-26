import Foundation
import WidgetEngineXPC

func installWidgetEngineService() {
    let serviceName = WidgetEngineXPC.embeddedServiceName() ?? "app.tunegram.mac.WidgetEngineService"
    WidgetEngineXPC.install(serviceName: serviceName)
}
