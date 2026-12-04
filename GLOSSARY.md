# Glossary

| Term | Meaning |
|---|---|
| **ORC** | OpenRiverCam. Open software that measures river surface velocity and discharge from video. Developed by LocalDevices. |
| **ORC-OS** | The Raspberry Pi operating system and web interface that runs ORC at a field station. Developed by LocalDevices. |
| **LiveORC** | The server that receives video and measurements from stations and shows them. Developed by LocalDevices. |
| **pyorc** | The Python library inside ORC that does the image analysis. |
| **LSPIV** | Large-scale particle image velocimetry. A method that estimates surface velocity by tracking surface features between video frames. |
| **Discharge** | The volume of water passing a river section per unit of time. Calculated from surface velocity and the shape of the cross-section. |
| **Cross-section** | The shape of the river channel at the measurement line, from a survey. |
| **Staff gauge** | A fixed scale on the bank or wall for reading the water level by eye. In Indonesia, *papan duga air*. |
| **Optical water level** | A water level estimated from the video image instead of from a sensor. |
| **h_a, v_surf, Q** | Labels on the station output image: the water level, the surface velocity and the discharge. |
| **BBWS** | Balai Besar Wilayah Sungai, a river basin organization in Indonesia. |
| **Pangolin** | A tunneled web proxy used to reach the stations remotely. |
| **GCP** | Ground control point. A surveyed point visible in the camera image. Used to calibrate the camera view to real-world coordinates. |
| **RTK / GNSS** | Satellite positioning with a correction signal. Used here for site surveys. |
| **Total station** | A surveying instrument that measures angles and distances to a prism. Used for the second, accepted survey at Sukabumi. |
| **RMSE** | Root-mean-square error. For the camera fit, the typical distance between where the model places a control point and where it was surveyed. It describes the camera calibration. It is not the accuracy of a discharge measurement. |
| **Duty cycle** | A schedule in which the station powers on, records, processes and shuts down, then waits for the next wake. At Sukabumi the cycle is 30 minutes. |
| **Witty Pi** | A power-management board for the Raspberry Pi that cuts power and sets wake alarms. |
| **PoE** | Power over Ethernet. One cable carries data and power to the camera. |
| **NAT64** | A mobile-network technique that lets a device with only an IPv6 address reach IPv4 servers. |
| **BOM** | Bill of materials. |
| **PMI** | Palang Merah Indonesia, the Indonesian Red Cross. |
| **IPB** | Institut Pertanian Bogor (Bogor Agricultural University). |
| **BHLK** | A partner institution (Balai Hidrologi dan Lingkungan Keairan) that brings data-processing and standards expertise. |
