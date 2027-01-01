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
  <unit>1</unit>
  <snapGrid>
    <Area>328.08</Area>
    <Granularity>0.1</Granularity>
    <Units>0</Units>
    <DefaultView>0</DefaultView>
    <Perspective>false</Perspective>
    <SnapVisibility>true</SnapVisibility>
    <Zoom>100</Zoom>
  </snapGrid>
  <pipeType>
    <name>Pipe 27mm.</name>
    <material>0</material>
    <innerDiameter>0.827</innerDiameter>
    <outerDiameter>1.063</outerDiameter>
    <length>9.84</length>
    <partNumber>9-10900</partNumber>
  </pipeType>
  <options>
    <BalanceMinLimit>80</BalanceMinLimit>
    <HoleSizeChange>0.02</HoleSizeChange>
    <MinHoleSize>0.079</MinHoleSize>
    <MaxHoleSize>0.315</MaxHoleSize>
    <MaxTransitTime>90</MaxTransitTime>
    <AlarmFactor>4</AlarmFactor>
    <Sensitivity>0.04</Sensitivity>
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
          <startX>-147.64</startX>
          <startY>0</startY>
          <startZ>29.53</startZ>
          <id>0</id>
          <aspiratorSpeed>6</aspiratorSpeed>
          <balanceMinLimit>80</balanceMinLimit>
          <changeHoleSizeBy>0.02</changeHoleSizeBy>
          <minHoleSize>0.079</minHoleSize>
          <maxHoleSize>0.315</maxHoleSize>
          <maxTransitTime>90</maxTransitTime>
          <alarmFactor>4</alarmFactor>
          <alarmFactorActivated>false</alarmFactorActivated>
          <sensitivity>0.04</sensitivity>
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
                  <startX>-147.64</startX>
                  <startY>0</startY>
                  <startZ>29.53</startZ>
                  <endX>-32.81</endX>
                  <endY>0</endY>
                  <endZ>29.53</endZ>
                  <referenceX>32.81</referenceX>
                  <referenceY>32.81</referenceY>
                  <section>0</section>
                  <id>1</id>
                  <holeDatabase>
                    <Hole xsi:type="Endcap">
                      <startX>-32.81</startX>
                      <startY>0</startY>
                      <startZ>29.53</startZ>
                      <referenceX>32.81</referenceX>
                      <referenceY>32.81</referenceY>
                      <id>2</id>
                      <index>0</index>
                      <holeSize>0.157</holeSize>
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