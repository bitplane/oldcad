<?xml version="1.0" encoding="utf-8"?>
<PipeLayout xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <properties>
    <FileName />
    <Location />
    <Designer />
    <Installer />
    <CompanyName />
    <Address1 />
    <Address2 />
    <Address3 />
    <Address4 />
    <PhoneNumber />
    <ContactName />
    <ContactTitle />
    <ProjectName />
    <ProjectNumber />
    <ProjectAccount />
    <Description />
  </properties>
  <pipecadVersion>3.7.0.144</pipecadVersion>
  <unit>0</unit>
  <snapGrid>
    <Area>100</Area>
    <Granularity>1</Granularity>
    <Units>0</Units>
    <DefaultView>0</DefaultView>
    <Perspective>false</Perspective>
    <SnapVisibility>true</SnapVisibility>
    <Zoom>100</Zoom>
  </snapGrid>
  <pipeType>
    <name>Pipe 27mm.</name>
    <material>0</material>
    <innerDiameter>21</innerDiameter>
    <outerDiameter>27</outerDiameter>
    <length>3</length>
    <partNumber>9-10900</partNumber>
  </pipeType>
  <options>
    <BalanceMinLimit>80</BalanceMinLimit>
    <HoleSizeChange>0.5</HoleSizeChange>
    <MinHoleSize>2</MinHoleSize>
    <MaxHoleSize>8</MaxHoleSize>
    <MaxTransitTime>90</MaxTransitTime>
    <AlarmFactor>4</AlarmFactor>
    <Sensitivity>0.13</Sensitivity>
    <AlarmFactorActivated>false</AlarmFactorActivated>
    <Temperature>20</Temperature>
    <Pressure>1013</Pressure>
    <AllDetectors>false</AllDetectors>
    <NoDilution>false</NoDilution>
    <DetectorType>MULTISENSE</DetectorType>
  </options>
  <floorDatabase>
    <Floor>
      <name>Floor</name>
      <layerTag>1</layerTag>
      <outlineDatabase />
      <curveDatabase />
      <detectorDatabase>
        <Detector>
          <name>Detector</name>
          <layerTag>2</layerTag>
          <startX>-45</startX>
          <startY>0</startY>
          <startZ>9</startZ>
          <id>0</id>
          <aspiratorSpeed>6</aspiratorSpeed>
          <balanceMinLimit>80</balanceMinLimit>
          <changeHoleSizeBy>0.5</changeHoleSizeBy>
          <minHoleSize>2</minHoleSize>
          <maxHoleSize>8</maxHoleSize>
          <maxTransitTime>90</maxTransitTime>
          <alarmFactor>4</alarmFactor>
          <alarmFactorActivated>false</alarmFactorActivated>
          <sensitivity>0.13</sensitivity>
          <pressure>1013</pressure>
          <temperature>20</temperature>
          <address>0</address>
          <isOblique>false</isOblique>
          <partNumber>0</partNumber>
          <type>MULTISENSE</type>
          <piperunDatabase>
            <Piperun>
              <name>Pipe 1</name>
              <layerTag>3</layerTag>
              <pipeDatabase>
                <Pipe>
                  <startX>-45</startX>
                  <startY>0</startY>
                  <startZ>9</startZ>
                  <endX>-10</endX>
                  <endY>0</endY>
                  <endZ>9</endZ>
                  <referenceX>10</referenceX>
                  <referenceY>10</referenceY>
                  <section>0</section>
                  <id>1</id>
                  <holeDatabase>
                    <Hole xsi:type="Endcap">
                      <startX>-10</startX>
                      <startY>0</startY>
                      <startZ>9</startZ>
                      <referenceX>10</referenceX>
                      <referenceY>10</referenceY>
                      <id>2</id>
                      <index>0</index>
                      <holeSize>4</holeSize>
                      <holeFlowRate>0</holeFlowRate>
                      <transitTime>0</transitTime>
                      <holeSensitivity>0</holeSensitivity>
                      <isTestPoint>false</isTestPoint>
                    </Hole>
                    <Hole>
                      <startX>-27</startX>
                      <startY>0</startY>
                      <startZ>9</startZ>
                      <referenceX>10</referenceX>
                      <referenceY>10</referenceY>
                      <id>3</id>
                      <index>0</index>
                      <holeSize>3</holeSize>
                      <holeFlowRate>0</holeFlowRate>
                      <transitTime>0</transitTime>
                      <holeSensitivity>0</holeSensitivity>
                      <isTestPoint>false</isTestPoint>
                    </Hole>
                  </holeDatabase>
                  <ancillaryDatabase />
                </Pipe>
              </pipeDatabase>
              <labelDatabase />
            </Piperun>
            <Piperun>
              <name>Pipe 2</name>
              <layerTag>4</layerTag>
              <pipeDatabase />
              <labelDatabase />
            </Piperun>
            <Piperun>
              <name>Pipe 3</name>
              <layerTag>5</layerTag>
              <pipeDatabase />
              <labelDatabase />
            </Piperun>
            <Piperun>
              <name>Pipe 4</name>
              <layerTag>6</layerTag>
              <pipeDatabase />
              <labelDatabase />
            </Piperun>
            <Piperun>
              <name>Exhaust Pipe</name>
              <layerTag>-7</layerTag>
              <pipeDatabase />
              <labelDatabase />
            </Piperun>
          </piperunDatabase>
          <labelDatabase />
        </Detector>
      </detectorDatabase>
      <labelDatabase />
      <imagesDatabase />
      <displayDatabase />
      <expansionDatabase />
      <relayCardDatabase />
      <virtualDetectorDatabase />
      <psuDatabase />
      <batteryDatabase />
    </Floor>
  </floorDatabase>
  <resultsDatabase />
</PipeLayout>