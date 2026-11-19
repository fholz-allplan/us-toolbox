<?xml version='1.0' encoding='utf-8'?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2027/schemas/PythonPart.xsd">
  <Script>
    <Name>RoundHatch\RoundHatch.py</Name>
    <Title>Round hatch</Title>
    <Version>1.9</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>
  <Page>
    <Name>Geometry</Name>
    <Text>Geometry</Text>
    <Parameters>
      <Parameter>
        <Name>OutputMode</Name>
        <Text>Create as</Text>
        <Value>0</Value>
        <ValueType>RadioButtonGroup</ValueType>
        <Parameters>
          <Parameter>
            <Name>OutputMode_0</Name>
            <Text>PythonPart</Text>
            <Value>0</Value>
            <ValueType>RadioButton</ValueType>
          </Parameter>
          <Parameter>
            <Name>OutputMode_1</Name>
            <Text>3D elements</Text>
            <Value>1</Value>
            <ValueType>RadioButton</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_slab</Name>
        <Text>Slab</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>Diameter</Name>
            <Text>Diameter</Text>
            <Value>1219.1999999999998</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
          </Parameter>
          <Parameter>
            <Name>Thickness</Name>
            <Text>Thickness</Text>
            <Value>152.39999999999998</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
          </Parameter>
          <Parameter>
            <Name>HatchRotation</Name>
            <Text>Hatch rotation</Text>
            <Value>0</Value>
            <ValueType>Angle</ValueType>
          </Parameter>
          <Parameter>
            <Name>MinEdge</Name>
            <Text>Min. concrete edge at openings</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_stem</Name>
        <Text>Stem</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>StemOn</Name>
            <Text>Stem</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>StemHeight</Name>
            <Text>Height</Text>
            <Value>203.2</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>StemOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>StemThickness</Name>
            <Text>Thickness</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>StemOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>StemOffset</Name>
            <Text>Distance from slab edge</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>StemOn == 1</Visible>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_lip</Name>
        <Text>Lip</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>LipOn</Name>
            <Text>Lip</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>LipPosition</Name>
            <Text>Position on stem</Text>
            <Value>0</Value>
            <ValueType>RadioButtonGroup</ValueType>
            <Visible>StemOn == 1 and LipOn == 1</Visible>
            <Parameters>
              <Parameter>
                <Name>LipPosition_0</Name>
                <Text>Outside face of stem</Text>
                <Value>0</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
              <Parameter>
                <Name>LipPosition_1</Name>
                <Text>Inside face of stem</Text>
                <Value>1</Value>
                <ValueType>RadioButton</ValueType>
              </Parameter>
            </Parameters>
          </Parameter>
          <Parameter>
            <Name>LipDepth</Name>
            <Text>Depth</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>LipOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>LipLength</Name>
            <Text>Length</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>LipOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>LipSlope</Name>
            <Text>Slope</Text>
            <Value>0.0</Value>
            <ValueType>Length</ValueType>
            <Visible>LipOn == 1</Visible>
            <MinValue>0</MinValue>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>Blockouts</Name>
    <Text>Blockouts</Text>
    <Parameters>
      <Parameter>
        <Name>BlockoutCount</Name>
        <Text>Number of openings</Text>
        <Value>1</Value>
        <ValueType>Integer</ValueType>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>OpeningNumber</Name>
        <Text>Opening number</Text>
        <Value>1</Value>
        <ValueType>Integer</ValueType>
        <MinValue>1</MinValue>
        <MaxValue>BlockoutCount</MaxValue>
        <Visible>BlockoutCount &gt; 0</Visible>
      </Parameter>
      <Parameter>
        <Name>grp_opening_details</Name>
        <Text>Opening details</Text>
        <Value>1</Value>
        <ValueType>Expander</ValueType>
        <Visible>BlockoutCount &gt; 0</Visible>
        <Parameters>
          <Parameter>
            <Name>BoShapeEdit</Name>
            <Text>Shape</Text>
            <Value>Round</Value>
            <ValueList>Round|Square</ValueList>
            <ValueType>StringComboBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>BoXEdit</Name>
            <Text>X offset</Text>
            <Value>0.0</Value>
            <ValueType>Length</ValueType>
          </Parameter>
          <Parameter>
            <Name>BoYEdit</Name>
            <Text>Y offset</Text>
            <Value>0.0</Value>
            <ValueType>Length</ValueType>
          </Parameter>
          <Parameter>
            <Name>BoDiameterEdit</Name>
            <Text>Diameter</Text>
            <Value>0</Value>
            <ValueType>Length</ValueType>
            <Visible>BoShapeEdit == "Round"</Visible>
          </Parameter>
          <Parameter>
            <Name>BoWidthEdit</Name>
            <Text>Width</Text>
            <Value>304.79999999999995</Value>
            <ValueType>Length</ValueType>
            <Visible>BoShapeEdit == "Square"</Visible>
          </Parameter>
          <Parameter>
            <Name>BoLengthEdit</Name>
            <Text>Length</Text>
            <Value>304.79999999999995</Value>
            <ValueType>Length</ValueType>
            <Visible>BoShapeEdit == "Square"</Visible>
          </Parameter>
          <Parameter>
            <Name>BoRotationEdit</Name>
            <Text>Rotation</Text>
            <Value>0.0</Value>
            <ValueType>Angle</ValueType>
            <Visible>BoShapeEdit == "Square"</Visible>
          </Parameter>
          <Parameter>
            <Name>BoReinfOnEdit</Name>
            <Text>Additional bars</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>BoReinfTypeEdit</Name>
            <Text>Type</Text>
            <Value>Diagonal</Value>
            <ValueList>Diagonal|Aligned</ValueList>
            <ValueType>StringComboBox</ValueType>
            <Visible>BoReinfOnEdit == 1 and BoShapeEdit == "Square"</Visible>
          </Parameter>
          <Parameter>
            <Name>BoReinfBarSizeEdit</Name>
            <Text>Bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>BoReinfOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoReinfProjectionEdit</Name>
            <Text>Overlap</Text>
            <Value>50.8</Value>
            <ValueType>Length</ValueType>
            <Visible>BoReinfOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoReinfCountEdit</Name>
            <Text>Bars per side</Text>
            <Value>1</Value>
            <ValueType>Integer</ValueType>
            <Visible>BoReinfOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoReinfLayerEdit</Name>
            <Text>Layer</Text>
            <Value>Bottom</Value>
            <ValueList>Top|Bottom|Both</ValueList>
            <ValueType>StringComboBox</ValueType>
            <Visible>BoReinfOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoFixtureOnEdit</Name>
            <Text>Fixture</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>BoFixtureFileEdit</Name>
            <Text>Fixture file</Text>
            <Value />
            <ValueType>String</ValueType>
            <ValueDialog>FixtureDialog</ValueDialog>
            <Visible>BoFixtureOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoFixtureFaceEdit</Name>
            <Text>Face</Text>
            <Value>Top</Value>
            <ValueList>Top|Bottom</ValueList>
            <ValueType>StringComboBox</ValueType>
            <Visible>BoFixtureOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoFixtureRotZEdit</Name>
            <Text>Rotation about Z</Text>
            <Value>0.0</Value>
            <ValueType>Angle</ValueType>
            <Visible>BoFixtureOnEdit == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BoFixtureRotYEdit</Name>
            <Text>Rotation about Y</Text>
            <Value>0.0</Value>
            <ValueType>Angle</ValueType>
            <Visible>BoFixtureOnEdit == 1</Visible>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>Reinforcement</Name>
    <Text>Reinforcement</Text>
    <Parameters>
      <Parameter>
        <Name>grp_general</Name>
        <Text>General</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>SteelGrade</Name>
            <Text>Steel grade</Text>
            <Value>-1</Value>
            <ValueType>ReinfSteelGrade</ValueType>
          </Parameter>
          <Parameter>
            <Name>ConcreteGrade</Name>
            <Text>Concrete grade</Text>
            <Value>-1</Value>
            <ValueType>ReinfConcreteGrade</ValueType>
          </Parameter>
          <Parameter>
            <Name>TopCover</Name>
            <Text>Top cover</Text>
            <Value>38.099999999999994</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>BotCover</Name>
            <Text>Bottom cover</Text>
            <Value>38.099999999999994</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>EdgeCover</Name>
            <Text>Edge cover</Text>
            <Value>38.099999999999994</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>OpeningCover</Name>
            <Text>Opening cover</Text>
            <Value>38.099999999999994</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_main_mat</Name>
        <Text>Main mat</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>TopMatOn</Name>
            <Text>Top mat</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>TopBarSize</Name>
            <Text>Top bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>TopMatOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>TopSpacing</Name>
            <Text>Top spacing</Text>
            <Value>152.39999999999998</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>TopMatOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BotMatOn</Name>
            <Text>Bottom mat</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>BotBarSize</Name>
            <Text>Bottom bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>BotMatOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>BotSpacing</Name>
            <Text>Bottom spacing</Text>
            <Value>152.39999999999998</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>BotMatOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>MatAngle</Name>
            <Text>Mat direction</Text>
            <Value>0</Value>
            <ValueType>Angle</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_radial_bars</Name>
        <Text>Radial bars</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>RadialOn</Name>
            <Text>Radial bars</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>RadialCount</Name>
            <Text>Count</Text>
            <Value>6</Value>
            <ValueType>Integer</ValueType>
            <MinValue>1</MinValue>
            <Visible>RadialOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialBarSize</Name>
            <Text>Bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>RadialOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialLayer</Name>
            <Text>Layer</Text>
            <Value>Bottom</Value>
            <ValueList>Top|Bottom|Both</ValueList>
            <ValueType>StringComboBox</ValueType>
            <Visible>RadialOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialInnerRadius</Name>
            <Text>Inner radius</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>RadialOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialRotation</Name>
            <Text>Rotate radial bar set</Text>
            <Value>0</Value>
            <ValueType>Angle</ValueType>
            <Visible>RadialOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialHookIntoStem</Name>
            <Text>Hook into stem</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
            <Visible>RadialOn == 1 and StemOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialHookLength</Name>
            <Text>Hook length</Text>
            <Value>152.39999999999998</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>RadialOn == 1 and StemOn == 1 and RadialHookIntoStem == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>RadialHookEdgeCover</Name>
            <Text>Hook edge cover</Text>
            <Value>38.1</Value>
            <ValueType>Length</ValueType>
            <Visible>RadialOn == 1 and StemOn == 1 and RadialHookIntoStem == 1</Visible>
            <MinValue>0</MinValue>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_circumferential_bars</Name>
        <Text>Circumferential bars</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>CircOn</Name>
            <Text>Circumferential bars</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>CircBarSize</Name>
            <Text>Bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>CircOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>CircLayer</Name>
            <Text>Slab layer</Text>
            <Value>Bottom</Value>
            <ValueList>Top|Bottom|Both</ValueList>
            <ValueType>StringComboBox</ValueType>
            <Visible>CircOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>CircSlabCount</Name>
            <Text>Rings in slab</Text>
            <Value>2</Value>
            <ValueType>Integer</ValueType>
            <MinValue>0</MinValue>
            <Visible>CircOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>CircSlabSpacing</Name>
            <Text>Ring spacing</Text>
            <Value>101.6</Value>
            <ValueType>Length</ValueType>
            <MinValue>1</MinValue>
            <Visible>CircOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>CircLap</Name>
            <Text>Lap length</Text>
            <Value>609.5999999999999</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>CircOn == 1</Visible>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>grp_wall_bars</Name>
        <Text>Wall reinforcement</Text>
        <Value>1</Value>
        <ValueType>Expander</ValueType>
        <Visible>StemOn == 1</Visible>
        <Parameters>
          <Parameter>
            <Name>CircStemOn</Name>
            <Text>Wall reinforcement</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
            <Visible>StemOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>StemBarType</Name>
            <Text>Type</Text>
            <Value>Rings</Value>
            <ValueType>StringComboBox</ValueType>
            <Visible>StemOn == 1 and CircStemOn == 1</Visible>
            <ValueList>Rings|Mesh</ValueList>
          </Parameter>
          <Parameter>
            <Name>StemBarSize</Name>
            <Text>Bar size</Text>
            <Value>12.7</Value>
            <ValueType>ReinfBarDiameter</ValueType>
            <Visible>StemOn == 1 and CircStemOn == 1 and StemBarType == "Rings"</Visible>
          </Parameter>
          <Parameter>
            <Name>CircStemCount</Name>
            <Text>Ring count</Text>
            <Value>2</Value>
            <ValueType>Integer</ValueType>
            <MinValue>1</MinValue>
            <Visible>StemOn == 1 and CircStemOn == 1 and StemBarType == "Rings"</Visible>
          </Parameter>
          <Parameter>
            <Name>CircStemCover</Name>
            <Text>Cover</Text>
            <Value>38.099999999999994</Value>
            <ValueType>Length</ValueType>
            <MinValue>0</MinValue>
            <Visible>StemOn == 1 and CircStemOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>StemBarLap</Name>
            <Text>Lap length</Text>
            <Value>609.6</Value>
            <ValueType>Length</ValueType>
            <Visible>StemOn == 1 and CircStemOn == 1</Visible>
            <MinValue>0</MinValue>
          </Parameter>
          <Parameter>
            <Name>StemMeshGroup</Name>
            <Text>Mesh catalog</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshGroup</ValueType>
            <Visible>StemOn == 1 and CircStemOn == 1 and StemBarType == "Mesh"</Visible>
          </Parameter>
          <Parameter>
            <Name>StemMeshType</Name>
            <Text>Mesh type</Text>
            <Value>-1</Value>
            <ValueType>ReinfMeshType</ValueType>
            <Visible>StemOn == 1 and CircStemOn == 1 and StemBarType == "Mesh"</Visible>
            <Constraint>StemMeshGroup</Constraint>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>Lifters</Name>
    <Text>Lifters</Text>
    <Parameters>
      <Parameter>
        <Name>LiftersOn</Name>
        <Text>Lifters</Text>
        <Value>1</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>LifterCount</Name>
        <Text>Number of lifters</Text>
        <Value>3</Value>
        <ValueType>RadioButtonGroup</ValueType>
        <Visible>LiftersOn == 1</Visible>
        <Parameters>
          <Parameter>
            <Name>LifterCount_0</Name>
            <Text>3</Text>
            <Value>3</Value>
            <ValueType>RadioButton</ValueType>
          </Parameter>
          <Parameter>
            <Name>LifterCount_1</Name>
            <Text>4</Text>
            <Value>4</Value>
            <ValueType>RadioButton</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>
      <Parameter>
        <Name>LifterFace</Name>
        <Text>Placement</Text>
        <Value>Top slab</Value>
        <ValueType>StringComboBox</ValueType>
        <Visible>LiftersOn == 1</Visible>
        <ValueList>Top slab|Bottom slab|Inside wall|Outside wall</ValueList>
      </Parameter>
      <Parameter>
        <Name>LifterEdgeDistance</Name>
        <Text>Distance from slab edge</Text>
        <Value>203.2</Value>
        <ValueType>Length</ValueType>
        <Visible>LiftersOn == 1 and (LifterFace == "Top slab" or LifterFace == "Bottom slab")</Visible>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>LifterWallDistance</Name>
        <Text>Distance from slab/wall interface</Text>
        <Value>101.6</Value>
        <ValueType>Length</ValueType>
        <Visible>LiftersOn == 1 and (LifterFace == "Inside wall" or LifterFace == "Outside wall")</Visible>
        <MinValue>0</MinValue>
      </Parameter>
      <Parameter>
        <Name>LifterRadius</Name>
        <Text>Radius from center of gravity</Text>
        <Value>406.4</Value>
        <ValueType>Length</ValueType>
        <MinValue>1</MinValue>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>LifterPatternRotation</Name>
        <Text>Rotate placement</Text>
        <Value>0</Value>
        <ValueType>Angle</ValueType>
        <Visible>LiftersOn == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>LifterOrientation</Name>
        <Text>Rotate lifter orientation</Text>
        <Value>0</Value>
        <ValueType>Angle</ValueType>
        <Visible>LiftersOn == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>LifterOrientRadial</Name>
        <Text>Orientation relative to radial</Text>
        <Value>1</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>LiftersOn == 1</Visible>
      </Parameter>
      <Parameter>
        <Name>LifterFile</Name>
        <Text>Lifter fixture</Text>
        <Value />
        <ValueType>String</ValueType>
        <ValueDialog>FixtureDialog</ValueDialog>
        <Visible>LiftersOn == 1</Visible>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>Fixtures</Name>
    <Text>Fixtures</Text>
    <Parameters>
      <Parameter>
        <Name>grp_center_of_gravity</Name>
        <Text>Center of gravity</Text>
        <ValueType>Expander</ValueType>
        <Parameters>
          <Parameter>
            <Name>CoGFixtureOn</Name>
            <Text>Center of gravity fixture</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
          <Parameter>
            <Name>CoGFixtureFile</Name>
            <Text>Fixture file</Text>
            <Value />
            <ValueType>String</ValueType>
            <ValueDialog>FixtureDialog</ValueDialog>
            <Visible>CoGFixtureOn == 1</Visible>
          </Parameter>
          <Parameter>
            <Name>CoGIncludeSteel</Name>
            <Text>Include steel in center of gravity</Text>
            <Value>0</Value>
            <ValueType>CheckBox</ValueType>
          </Parameter>
        </Parameters>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>Results</Name>
    <Text>Results</Text>
    <Parameters>
      <Parameter>
        <Name>WarningText</Name>
        <Text>Messages</Text>
        <Value>OK</Value>
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>QtyVolume</Name>
        <Text>Concrete volume</Text>
        <Value />
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>QtyWeight</Name>
        <Text>Concrete weight</Text>
        <Value />
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>QtyRebar</Name>
        <Text>Rebar weight</Text>
        <Value />
        <ValueType>Text</ValueType>
      </Parameter>
      <Parameter>
        <Name>QtyCoG</Name>
        <Text>Center of gravity</Text>
        <Value />
        <ValueType>Text</ValueType>
      </Parameter>
    </Parameters>
  </Page>
  <Page>
    <Name>OpeningStorage</Name>
    <Text>Opening storage</Text>
    <Visible>False</Visible>
    <Parameters>
      <Parameter>
        <Name>OpeningStorageCount</Name>
        <Text>Stored opening capacity</Text>
        <Value>1</Value>
        <ValueType>Integer</ValueType>
        <Visible>False</Visible>
      </Parameter>
      <Parameter>
        <Name>BoShape</Name>
        <Text>Shape</Text>
        <Value>["Round"]</Value>
        <ValueList>Round|Square</ValueList>
        <ValueType>StringComboBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoX</Name>
        <Text>X offset</Text>
        <Value>[0.0]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoY</Name>
        <Text>Y offset</Text>
        <Value>[0.0]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoDiameter</Name>
        <Text>Diameter</Text>
        <Value>[0]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoWidth</Name>
        <Text>Width</Text>
        <Value>[304.79999999999995]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoLength</Name>
        <Text>Length</Text>
        <Value>[304.79999999999995]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoRotation</Name>
        <Text>Rotation</Text>
        <Value>[0.0]</Value>
        <ValueType>Angle</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfOn</Name>
        <Text>Additional bars</Text>
        <Value>[0]</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfType</Name>
        <Text>Type</Text>
        <Value>["Diagonal"]</Value>
        <ValueList>Diagonal|Aligned</ValueList>
        <ValueType>StringComboBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfBarSize</Name>
        <Text>Bar size</Text>
        <Value>[12.7]</Value>
        <ValueType>ReinfBarDiameter</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfProjection</Name>
        <Text>Overlap</Text>
        <Value>[50.8]</Value>
        <ValueType>Length</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfCount</Name>
        <Text>Bars per side</Text>
        <Value>[1]</Value>
        <ValueType>Integer</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoReinfLayer</Name>
        <Text>Layer</Text>
        <Value>["Bottom"]</Value>
        <ValueList>Top|Bottom|Both</ValueList>
        <ValueType>StringComboBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoFixtureOn</Name>
        <Text>Fixture</Text>
        <Value>[0]</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoFixtureFile</Name>
        <Text>Fixture file</Text>
        <Value>[""]</Value>
        <ValueType>String</ValueType>
        <ValueDialog>FixtureDialog</ValueDialog>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoFixtureFace</Name>
        <Text>Face</Text>
        <Value>["Top"]</Value>
        <ValueList>Top|Bottom</ValueList>
        <ValueType>StringComboBox</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoFixtureRotZ</Name>
        <Text>Rotation about Z</Text>
        <Value>[0.0]</Value>
        <ValueType>Angle</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>BoFixtureRotY</Name>
        <Text>Rotation about Y</Text>
        <Value>[0.0]</Value>
        <ValueType>Angle</ValueType>
        <Visible>False</Visible>
        <Dimensions>OpeningStorageCount</Dimensions>
      </Parameter>
      <Parameter>
        <Name>OpeningEditorIndex</Name>
        <Text>Stored editor index</Text>
        <Value>0</Value>
        <ValueType>Integer</ValueType>
        <Visible>False</Visible>
      </Parameter>
    </Parameters>
  </Page>
</Element>