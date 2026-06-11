<?xml version="1.0" encoding="utf-8"?>
<Element>
  <Script>
    <Name>AllbauParts\Wingwall.py</Name>
    <Title>Wingwall</Title>
    <Version>1.0.1.29</Version>
    <ReadLastInput>True</ReadLastInput>
  </Script>
  <Page>
    <Name>ModellingPage</Name>
    <Text>Modelling</Text>
    <Parameter>
      <Name>SaveAsExpander</Name>
      <Text>General</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>SaveAsRadioGroup</Name>
        <Text>Save as</Text>
        <Value>1</Value>
        <ValueType>RadioButtonGroup</ValueType>
        <Parameter>
            <Name>SaveAsModel3D</Name>
            <Text>3D Model</Text>
            <Value>0</Value>
            <ValueType>RadioButton</ValueType>
        </Parameter>
        <Parameter>
            <Name>SaveAsPP</Name>
            <Text>PythonPart</Text>
            <Value>1</Value>
            <ValueType>RadioButton</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>SpecialValuesExpander</Name>
      <Text>Special values</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
			<Parameter>
				<Name>VolumeRow</Name>
				<Text>Volume</Text>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Volume</Name>
					<Text>Volume</Text>
					<Value>0.0</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>VolumeUnit</Name>
					<Value>ft³</Value>
					<Text>ft³</Text>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
      <Parameter>
				<Name>SurfaceRow</Name>
				<Text>Surface</Text>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Surface</Name>
					<Text>Surface</Text>
					<Value>0.0</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>SurfaceUnit</Name>
					<Value>ft²</Value>
					<Text>ft²</Text>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
      <Parameter>
				<Name>DensityRow</Name>
				<Text>Density</Text>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Density</Name>
					<Text>Density</Text>
					<Value>150</Value>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>DensityUnit</Name>
					<Value>lb/ft³</Value>
					<Text>lb/ft³</Text>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
			<Parameter>
				<Name>WeightRow</Name>
				<Text>Weight</Text>
				<ValueType>Row</ValueType>
				<Parameter>
					<Name>Weight</Name>
					<Text>Weight</Text>
					<Value>0.0</Value>
					<Enable>False</Enable>
					<ValueType>Double</ValueType>
				</Parameter>
				<Parameter>
					<Name>WeightUnit</Name>
					<Value>lb</Value>
					<Text>lb</Text>
					<ValueType>Text</ValueType>
				</Parameter>
			</Parameter>
      <Parameter>
				<Name>SpecialValuesSeparator</Name>
				<ValueType>Separator</ValueType>
			</Parameter>
			<Parameter>
				<Name>IsViewGravityPointEnabled</Name>
				<Text>Show center of gravity</Text>
				<Value>False</Value>
				<ValueType>CheckBox</ValueType>
			</Parameter>
			<Parameter>
				<Name>GravityPointX</Name>
				<Text>X</Text>
				<Value>0.</Value>
				<ValueType>Length</ValueType>
				<Visible>IsViewGravityPointEnabled == True</Visible>
				<Enable>False</Enable>
			</Parameter>
			<Parameter>
				<Name>GravityPointY</Name>
				<Text>Y</Text>
				<Value>0.</Value>
				<ValueType>Length</ValueType>
				<Visible>IsViewGravityPointEnabled == True</Visible>
				<Enable>False</Enable>
			</Parameter>
			<Parameter>
				<Name>GravityPointZ</Name>
				<Text>Z</Text>
				<Value>0.</Value>
				<ValueType>Length</ValueType>
				<Visible>IsViewGravityPointEnabled == True</Visible>
				<Enable>False</Enable>
			</Parameter>
			<Parameter>
				<Name>SymbolSize</Name>
				<Text>Symbol size</Text>
				<Visible>IsViewGravityPointEnabled == True</Visible>
				<Value>0</Value>
				<ValueType>RadioButtonGroup</ValueType>
				<Parameter>
					<Name>SymbolSizeSmall</Name>
					<Text>Small</Text>
					<Value>0</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>SymbolSizeMedium</Name>
					<Text>Medium</Text>
					<Value>1</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
				<Parameter>
					<Name>SymbolSizeLarge</Name>
					<Text>Large</Text>
					<Value>2</Value>
					<ValueType>RadioButton</ValueType>
				</Parameter>
			</Parameter>
    </Parameter>
    <Parameter>
      <Name>AttributesExpander</Name>
      <Text>Attribute</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IFC_ObjectType</Name>
        <Text>IFC_ObjectType</Text>
        <Value>IfcWall</Value>
        <ValueList>Undefined|IfcBeam|IfcChimney|IfcColumn|IfcCovering|IfcCurtainWall|IfcDoor|IfcElementAssembly|IfcFooting|IfcFurniture|IfcMember|IfcPile|IfcPlate|IfcRailing|IfcRamp|IfcRoof|IfcShadingDevice|IfcSlab|IfcStair|IfcWall|IfcWindow</ValueList>
        <ValueType>StringComboBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>IFC_ObjectSubType</Name>
        <Text>IFC_ObjectSubType</Text>
        <Value>WINGWALL</Value>
        <ValueType>String</ValueType>
      </Parameter>
      <Parameter>
        <Name>IFC_Name</Name>
        <Text>IFC_Name</Text>
        <Value>Wingwall</Value>
        <ValueType>String</ValueType>
      </Parameter>
      <Parameter>
        <Name>IFC_Material</Name>
        <Text>IFC_Material</Text>
        <Value>Concrete</Value>
        <ValueType>String</ValueType>
      </Parameter>
    </Parameter>
  </Page>
  <Page>
    <Name>GeometryPage</Name>
    <Text>Geometry</Text>
    <Parameter>
      <Name>Picture</Name>
      <Value>WingwallPalette.png</Value>
      <Orientation>Right</Orientation>
      <ValueType>Picture</ValueType>
    </Parameter>
    <Parameter>
      <Name>ExpanderGeometryProperties</Name>
      <Text>Geometry parameters</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>SkewWingwall</Name>
        <Text>Wingwall skew</Text>
        <Value>45.</Value>
        <ValueType>Angle</ValueType>
        <MinValue>0</MinValue>
        <MaxValue>90.</MaxValue>
      </Parameter>
      <Parameter>
        <Name>RowWallThickness</Name>
        <Text>Wall thickness</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallThickness</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <MinValue>101.6</MinValue>
        </Parameter>
        <Parameter>
          <Name>WallThicknessParamPicture</Name>
          <Value>param01.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWallHeight</Name>
        <Text>Wall height</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallHeight</Name>
          <Value>3048.</Value>
          <ValueType>Length</ValueType>
          <MinValue>WallCopingHeight + 0.1</MinValue>
        </Parameter>
        <Parameter>
          <Name>WallHeightParamPicture</Name>
          <Value>param02.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWallHeightEnd</Name>
        <Text>Wall height at the end</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallHeightEnd</Name>
          <Value>1524.</Value>
          <ValueType>Length</ValueType>
          <MinValue>WallCopingHeight + 0.1</MinValue>
        </Parameter>
        <Parameter>
          <Name>WallHeightEndParamPicture</Name>
          <Value>param03.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowStemWallLength</Name>
        <Text>Stem wall length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemWallLength</Name>
          <Value>1524.</Value>
          <ValueType>Length</ValueType>
          <MinValue>WallThickness</MinValue>
        </Parameter>
        <Parameter>
          <Name>StemWallLengthParamPicture</Name>
          <Value>param04.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWingwallLength</Name>
        <Text>Wingwall length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLength</Name>
          <Value>3657.6</Value>
          <ValueType>Length</ValueType>
          <MinValue>WingwallStemLength + 0.1</MinValue>
        </Parameter>
        <Parameter>
          <Name>WingwallLengthParamPicture</Name>
          <Value>param05.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWingwallStemLength</Name>
        <Text>Wingwall stem length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallStemLength</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
          <MinValue>0.1</MinValue>
          <MaxValue>WingwallLength + 0.1</MaxValue>
        </Parameter>
        <Parameter>
          <Name>WingwallStemLengthParamPicture</Name>
          <Value>param06.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWallCopingHeight</Name>
        <Text>Wall coping height</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallCopingHeight</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <MinValue>0.1</MinValue>
          <MaxValue>(((WallHeight > WallHeightEnd) * WallHeightEnd + (WallHeightEnd > WallHeight) * WallHeight) + (WallHeightEnd == WallHeight) * WallHeight) - 0.1</MaxValue>
        </Parameter>
        <Parameter>
          <Name>WallCopingHeightParamPicture</Name>
          <Value>param07.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWallCopingOverhang</Name>
        <Text>Wall coping overhang</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallCopingOverhang</Name>
          <Value>50.8</Value>
          <ValueType>Length</ValueType>
          <MinValue>0.1</MinValue>
        </Parameter>
        <Parameter>
          <Name>WallCopingOverhangParamPicture</Name>
          <Value>param08.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowFooterDepth</Name>
        <Text>Footer depth</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>FooterDepth</Name>
          <Value>457.2</Value>
          <ValueType>Length</ValueType>
          <MinValue>152.4</MinValue>
        </Parameter>
        <Parameter>
          <Name>FooterDepthParamPicture</Name>
          <Value>param09.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWallStemFooterWidth</Name>
        <Text>Wall stem footer width</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WallStemFooterWidth</Name>
          <Value>3048.</Value>
          <ValueType>Length</ValueType>
          <MinValue>FrontStemFooterWidth + WallThickness</MinValue>
        </Parameter>
        <Parameter>
          <Name>WallStemFooterWidthParamPicture</Name>
          <Value>param10.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowWingwallFooterWidth</Name>
        <Text>Wingwall footer width</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallFooterWidth</Name>
          <Value>3048.</Value>
          <ValueType>Length</ValueType>
          <MinValue>FrontWingwallFooterWidth + WallThickness</MinValue>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterWidthParamPicture</Name>
          <Value>param11.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowFrontStemFooterWidth</Name>
        <Text>Front stem footer width</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>FrontStemFooterWidth</Name>
          <Value>457.2</Value>
          <ValueType>Length</ValueType>
          <MinValue>0</MinValue>
        </Parameter>
        <Parameter>
          <Name>FrontStemFooterWidthParamPicture</Name>
          <Value>param12.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowFrontWingwallFooterWidth</Name>
        <Text>Front wingwall footer width</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>FrontWingwallFooterWidth</Name>
          <Value>457.2</Value>
          <ValueType>Length</ValueType>
          <MinValue>0</MinValue>
        </Parameter>
        <Parameter>
          <Name>RowFrontWingwallFooterWidthParamPicture</Name>
          <Value>param13.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowKeyedConstructionJointWidth</Name>
        <Text>Keyed construction joint width</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>KeyedConstructionJointWidth</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <MinValue>0</MinValue>
          <MaxValue>WallThickness</MaxValue>
        </Parameter>
        <Parameter>
          <Name>RowKeyedConstructionJointWidthParamPicture</Name>
          <Value>param14.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RowKeyedConstructionJointHeight</Name>
        <Text>Keyed construction joint height</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>KeyedConstructionJointHeight</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <MaxValue>WallHeightEnd</MaxValue>
        </Parameter>
        <Parameter>
          <Name>RowKeyedConstructionJointHeightPicture</Name>
          <Value>param15.png</Value>
          <ValueType>Picture</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
  </Page>
  <Page>
    <Name>CommonPage</Name>
    <Text>Common</Text>
    <Parameter>
      <Name>Layer</Name>
      <Text>Layer</Text>
      <Value>-1</Value>
      <ValueType>Layer</ValueType>
    </Parameter>
    <Parameter>
      <Name>Pen</Name>
      <Text>Pen</Text>
      <Value>1</Value>
      <ValueType>Pen</ValueType>
    </Parameter>
    <Parameter>
      <Name>PenByLayer</Name>
      <Text>Pen by layer</Text>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>Stroke</Name>
      <Text>Linetype</Text>
      <Value>1</Value>
      <ValueType>Stroke</ValueType>
    </Parameter>
    <Parameter>
      <Name>StrokeByLayer</Name>
      <Text>Linetype by layer</Text>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>Color</Name>
      <Text>Color</Text>
      <Value>7</Value>
      <ValueType>Color</ValueType>
    </Parameter>
    <Parameter>
      <Name>ColorByLayer</Name>
      <Text>Color by layer</Text>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>UseGlobalProperties</Name>
      <Text>Use global settings for pen, linetype, color</Text>
      <Value>False</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
  </Page>
  <Page>
    <Name>ReinforcementPage</Name>
    <Text>Reinforcement</Text>
    <Parameter>
      <Name>IsReinforcementIncluded</Name>
      <Text>Create reinforcement</Text>
      <Value>True</Value>
      <ValueType>CheckBox</ValueType>
    </Parameter>
    <Parameter>
      <Name>ReinforcementSteelGrade</Name>
      <Text>Steel grade</Text>
      <Value>4</Value>
      <ValueType>ReinfSteelGrade</ValueType>
      <Enable>IsReinforcementIncluded == True</Enable>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallFooterLongitudinalProperties</Name>
      <Text>Stem wall footer longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallFooterLongitudinalReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>H-spacing</Name>
            <Value>H-spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>V-spacing</Name>
            <Value>V-spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallFooterLongitudinalBarDiameter</Name>
          <Value>19.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalHorizontalBarSpacing</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalVerticalBarSpacing</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallFooterLongitudinalTopConcreteCover</Name>
          <Value>50.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalBottomConcreteCover</Name>
          <Value>50.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalSideConcreteCover</Name>
          <Value>50.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallFooterLongitudinalHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallFooterLongitudinalStartHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsStemwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalEndHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsStemwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallFooterLongitudinalStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsStemwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallFooterLongitudinalEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallFooterLongitudinalReinforcementIncluded == True and IsStemwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallFooterLongitudinalProperties</Name>
      <Text>Wingwall footer longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallFooterLongitudinalReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>H-spacing</Name>
            <Value>H-spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>V-spacing</Name>
            <Value>V-spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallFooterLongitudinalBarDiameter</Name>
          <Value>19.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalHorizontalBarSpacing</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalVerticalBarSpacing</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallFooterLongitudinalTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallFooterLongitudinalHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallFooterLongitudinalStartHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsWingwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalEndHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsWingwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallFooterLongitudinalStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsWingwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterLongitudinalEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallFooterLongitudinalReinforcementIncluded == True and IsWingwallFooterLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallLShapedFrontProperties</Name>
      <Text>Stem wall L-shaped bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallLShapedFrontReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedFrontBarDiameter</Name>
          <Value>25.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedFrontBarSpacing</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemwallLShapedFrontHookLength</Name>
        <Text>Hook length</Text>
        <Value>304.8</Value>
        <ValueType>Length</ValueType>
        <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedFrontTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedFrontBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedFrontSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLShapedFrontHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedFrontStartHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsStemwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedFrontEndHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsStemwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedFrontStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsStemwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedFrontEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsStemwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLShapedFrontBackBarsDifferent</Name>
        <Text>Back bars different</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallLShapedBackroperties</Name>
      <Text>Stem wall L-shaped bars (back)</Text>
      <Value>False</Value>
      <Visible>IsStemwallLShapedFrontBackBarsDifferent == True</Visible>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallLShapedBackReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedBackBarDiameter</Name>
          <Value>10.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedBackBarSpacing</Name>
          <Value>500.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemwallLShapedBackHookLength</Name>
        <Text>Hook length</Text>
        <Value>100.0</Value>
        <ValueType>Length</ValueType>
        <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedBackTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedBackBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedBackSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLShapedBackHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedBackStartHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsStemwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedBackEndHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsStemwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLShapedBackStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsStemwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLShapedBackEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLShapedBackReinforcementIncluded == True and IsStemwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallLShapedFrontProperties</Name>
      <Text>Wingwall L-shaped bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallLShapedFrontReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedFrontBarDiameter</Name>
          <Value>25.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedFrontBarSpacing</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallLShapedFrontHookLength</Name>
        <Text>Hook length</Text>
        <Value>304.8</Value>
        <ValueType>Length</ValueType>
        <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedFrontTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedFrontBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedFrontSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLShapedFrontHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedFrontStartHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsWingwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedFrontEndHookLength</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsWingwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedFrontStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsWingwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedFrontEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLShapedFrontReinforcementIncluded == True and IsWingwallLShapedFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLShapedFrontBackBarsDifferent</Name>
        <Text>Back bars different</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLShapedFrontReinforcementIncluded and IsReinforcementIncluded == True</Enable>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallLShapedBackProperties</Name>
      <Text>Wingwall L-shaped bars (back)</Text>
      <Value>False</Value>
      <Visible>IsWingwallLShapedFrontBackBarsDifferent == True</Visible>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallLShapedBackReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedBackBarDiameter</Name>
          <Value>10.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedBackBarSpacing</Name>
          <Value>500.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallLShapedBackHookLength</Name>
        <Text>Hook length</Text>
        <Value>100.0</Value>
        <ValueType>Length</ValueType>
        <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedBackTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedBackBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedBackSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLShapedBackHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedBackStartHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsWingwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedBackEndHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsWingwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLShapedBackStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsWingwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLShapedBackEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLShapedBackReinforcementIncluded == True and IsWingwallLShapedBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallLongitudinalFrontProperties</Name>
      <Text>Stem wall longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallLongitudinalFrontReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalFrontBarDiameter</Name>
          <Value>19.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalFrontBarSpacing</Name>
          <Value>304.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Min-Top</Name>
            <Value>Min-Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Min-Bottom</Name>
            <Value>Min-Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalFrontTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalFrontBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalFrontSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLongitudinalFrontHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalFrontStartHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsStemwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalFrontEndHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsStemwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalFrontStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsStemwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalFrontEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsStemwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLongitudinalFrontBackBarsDifferent</Name>
        <Text>Back bars different</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallLongitudinalBackProperties</Name>
      <Text>Stem wall longitudinal bars (back)</Text>
      <Value>False</Value>
      <Visible>IsStemwallLongitudinalFrontBackBarsDifferent == True</Visible>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallLongitudinalBackReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalBackBarDiameter</Name>
          <Value>10.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalBackBarSpacing</Name>
          <Value>500.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Min-Top</Name>
            <Value>Min-Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Min-Bottom</Name>
            <Value>Min-Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalBackTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalBackBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalBackSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallLongitudinalBackHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalBackStartHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsStemwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalBackEndHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsStemwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallLongitudinalBackStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsStemwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallLongitudinalBackEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallLongitudinalBackReinforcementIncluded == True and IsStemwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallLongitudinalFrontProperties</Name>
      <Text>Wingwall longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallLongitudinalFrontReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalFrontBarDiameter</Name>
          <Value>19.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalFrontBarSpacing</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Min-Top</Name>
            <Value>Min-Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Min-Bottom</Name>
            <Value>Min-Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalFrontTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalFrontBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalFrontSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLongitudinalFrontHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalFrontStartHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsWingwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalFrontEndHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsWingwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalFrontStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsWingwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalFrontEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsWingwallLongitudinalFrontHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLongitudinalFrontBackBarsDifferent</Name>
        <Text>Back bars different</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLongitudinalFrontReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallLongitudinalBackProperties</Name>
      <Text>Wingwall longitudinal bars (back)</Text>
      <Value>False</Value>
      <Visible>IsWingwallLongitudinalFrontBackBarsDifferent == True</Visible>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallLongitudinalBackReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalBackBarDiameter</Name>
          <Value>10.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalBackBarSpacing</Name>
          <Value>500.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Min-Top</Name>
            <Value>Min-Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Min-Bottom</Name>
            <Value>Min-Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Min-Side</Name>
            <Value>Min-Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalBackTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalBackBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalBackSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallLongitudinalBackHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalBackStartHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsWingwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalBackEndHookLength</Name>
          <Value>100.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsWingwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallLongitudinalBackStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsWingwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallLongitudinalBackEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallLongitudinalBackReinforcementIncluded == True and IsWingwallLongitudinalBackHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallCopingStirrupProperties</Name>
      <Text>Stem wall coping stirrup bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallCopingStirrupReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingStirrupBarDiameter</Name>
          <Value>13.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingStirrupBarSpacing</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingStirrupTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingStirrupBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingStirrupSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallCopingStirrupClosed</Name>
        <Text>Closed stirrup</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>IsStemwallCopingStirrupHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>IsStemwallCopingStirrupClosed == False</Visible>
        <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingStirrupStartHookLength</Name>
          <Text>Start hook length</Text>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and (IsStemwallCopingStirrupHooksIncluded == True or IsStemwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingStirrupEndHookLength</Name>
          <Text>End hook length</Text>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and (IsStemwallCopingStirrupHooksIncluded == True or IsStemwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingStirrupStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and (IsStemwallCopingStirrupHooksIncluded == True or IsStemwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingStirrupEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallCopingStirrupReinforcementIncluded == True and (IsStemwallCopingStirrupHooksIncluded == True or IsStemwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallCopingStirrupProperties</Name>
      <Text>Wingwall coping stirrup bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallCopingStirrupReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>BarParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Diameter</Name>
            <Value>Diameter</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Spacing</Name>
            <Value>Spacing</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BarParamsValueRow</Name>
        <Text>Bar</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingStirrupBarDiameter</Name>
          <Value>13.0</Value>
          <ValueType>ReinfBarDiameter</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingStirrupBarSpacing</Name>
          <Value>152.4</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingStirrupTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingStirrupBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingStirrupSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallCopingStirrupClosed</Name>
        <Text>Closed stirrup</Text>
        <Value>False</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>IsWingwallCopingStirrupHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Visible>IsWingwallCopingStirrupClosed == False</Visible>
        <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingStirrupStartHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and (IsWingwallCopingStirrupHooksIncluded == True or IsWingwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingStirrupEndHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and (IsWingwallCopingStirrupHooksIncluded == True or IsWingwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingStirrupStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and (IsWingwallCopingStirrupHooksIncluded == True or IsWingwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingStirrupEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallCopingStirrupReinforcementIncluded == True and (IsWingwallCopingStirrupHooksIncluded == True or IsWingwallCopingStirrupClosed == True) and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallCopingLongitudinalProperties</Name>
      <Text>Stem wall coping longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsStemwallCopingLongitudinalReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>StemwallCopingLongitudinalBarDiameter</Name>
        <Text>Bar diameter</Text>
        <Value>19.0</Value>
        <ValueType>ReinfBarDiameter</ValueType>
        <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingLongitudinalTopConcreteCover</Name>
          <Value>50.8</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingLongitudinalBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingLongitudinalSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsStemwallCopingLongitudinalHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingLongitudinalStartHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsStemwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingLongitudinalEndHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsStemwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>StemwallCopingLongitudinalStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsStemwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>StemwallCopingLongitudinalEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsStemwallCopingLongitudinalReinforcementIncluded == True and IsStemwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallCopingLongitudinalProperties</Name>
      <Text>Wingwall coping longitudinal bars</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsWingwallCopingLongitudinalReinforcementIncluded</Name>
        <Text>Include reinforcement</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>WingwallCopingLongitudinalBarDiameter</Name>
        <Text>Bar diameter</Text>
        <Value>19.0</Value>
        <ValueType>ReinfBarDiameter</ValueType>
        <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Top</Name>
            <Value>Top</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Bottom</Name>
            <Value>Bottom</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Side</Name>
            <Value>Side</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ConcreteCoversValueRow</Name>
        <Text>Concrete cover</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingLongitudinalTopConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingLongitudinalBottomConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingLongitudinalSideConcreteCover</Name>
          <Value>25.0</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsWingwallCopingLongitudinalHooksIncluded</Name>
        <Text>Include hooks</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
        <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsReinforcementIncluded == True</Enable>
      </Parameter>
      <Parameter>
        <Name>HooksTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Start</Name>
            <Value>Start</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>End</Name>
            <Value>End</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksLengthValueRow</Name>
        <Text>Hook length</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingLongitudinalStartHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsWingwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingLongitudinalEndHookLength</Name>
          <Value>101.6</Value>
          <ValueType>Length</ValueType>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsWingwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HooksAngleValueRow</Name>
        <Text>Hook angle</Text>
        <ValueType>Row</ValueType>
        <Parameter>
          <Name>WingwallCopingLongitudinalStartHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsWingwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
        <Parameter>
          <Name>WingwallCopingLongitudinalEndHookAngle</Name>
          <Value>90.</Value>
          <ValueType>Angle</ValueType>
          <MinValue>-180.</MinValue>
          <MaxValue>180.</MaxValue>
          <Enable>IsWingwallCopingLongitudinalReinforcementIncluded == True and IsWingwallCopingLongitudinalHooksIncluded == True and IsReinforcementIncluded == True</Enable>
        </Parameter>
      </Parameter>
    </Parameter>
  </Page>
  <Page>
    <Name>ViewsPage</Name>
    <Text>Views</Text>
    <Parameter>
      <Name>ExpanderViewsProperties</Name>
      <Text>Views</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>IsPlanViewEnabled</Name>
        <Text>Plan view</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>PlanViewSeparator</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>IsStemwallSectionViewEnabled</Name>
        <Text>Stem wall section view</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>StemwallSectionViewSeparator</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>IsWingwallSectionViewEnabled</Name>
        <Text>Wingwall section view</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
      <Parameter>
        <Name>WingwallSectionViewSeparator</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>IsIsometricViewEnabled</Name>
        <Text>Isometric view</Text>
        <Value>True</Value>
        <ValueType>CheckBox</ValueType>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderPlanViewProperties</Name>
      <Text>Plan view</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>PlanViewPositionRow</Name>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>PositionPlanView</Name>
            <Text>Position</Text>
            <Value>(0,3048.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ExpanderPlanViewProperties</Name>
        <Text>Plan view</Text>
        <Value>False</Value>
        <ValueType>Expander</ValueType>
      </Parameter>
      <Parameter>
        <Name>PlanViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Offset</Name>
            <Value>Offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LabelPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Label</Text>
        <Parameter>
          <Name>LabelPlanView</Name>
          <Value>Plan View</Value>
          <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LabelOffsetPlanView</Name>
          <Value>1524.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallCopingOverhangDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall coping overhang</Text>
        <Parameter>
          <Name>WallCopingOverhangDimensionTextPlanView</Name>
          <Value></Value>
          <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallCopingOverhangDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallStemFooterWidthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall stem footer width</Text>
        <Parameter>
            <Name>WallStemFooterWidthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallStemFooterWidthDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallFooterWidthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wingwall footer width</Text>
        <Parameter>
            <Name>WingwallFooterWidthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WingwallFooterWidthDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemWallLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Stem wall length</Text>
        <Parameter>
            <Name>StemWallLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>StemWallLengthDimensionOffsetPlanView</Name>
          <Value>1219.2</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wingwall length</Text>
        <Parameter>
            <Name>WingwallLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WingwallLengthDimensionOffsetPlanView</Name>
          <Value>1219.2</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FrontStemFooterWidthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Front stem footer width</Text>
        <Parameter>
            <Name>FrontStemFooterWidthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FrontStemFooterWidthDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FrontWingwallFooterWidthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Front wingwall footer width</Text>
        <Parameter>
            <Name>FrontWingwallFooterWidthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FrontWingwallFooterWidthDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LeftStemFooterLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Left stem footer length</Text>
        <Parameter>
            <Name>LeftStemFooterLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LeftStemFooterLengthDimensionOffsetPlanView</Name>
          <Value>1219.2</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LeftWingwallFooterLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Left wingwall footer length</Text>
        <Parameter>
            <Name>LeftWingwallFooterLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LeftWingwallFooterLengthDimensionOffsetPlanView</Name>
          <Value>1219.2</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RightStemFooterLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Right stem footer length</Text>
        <Parameter>
            <Name>RightStemFooterLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>RightStemFooterLengthDimensionOffsetPlanView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>RightWingwallFooterLengthDimensionPlanViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Right wingwall footer length</Text>
        <Parameter>
            <Name>RightWingwallFooterLengthDimensionTextPlanView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>RightWingwallFooterLengthDimensionOffsetPlanView</Name>
          <Value>500.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderStemwallSectionViewProperties</Name>
      <Text>Stem wall section view</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>PositionRowStemwallSectionView</Name>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>PositionStemwallSectionView</Name>
            <Text>Position</Text>
            <Value>(10160,3048)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Offset</Name>
            <Value>Offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LabelStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Label</Text>
        <Parameter>
          <Name>LabelStemwallSectionView</Name>
          <Value>Stemwall section view</Value>
          <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LabelOffsetStemwallSectionView</Name>
          <Value>1778.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallHeightDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall height</Text>
        <Parameter>
            <Name>WallHeightDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallHeightDimensionOffsetStemwallSectionView</Name>
          <Value>3810.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallThicknessDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall thickness</Text>
        <Parameter>
            <Name>WallThicknessDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallThicknessDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallCopingHeightDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall coping height</Text>
        <Parameter>
            <Name>WallCopingHeightDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallCopingHeightDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallCopingOverhangDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall coping overhang</Text>
        <Parameter>
            <Name>WallCopingOverhangDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallCopingOverhangDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FooterDepthDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Footer depth</Text>
        <Parameter>
            <Name>FooterDepthDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FooterDepthDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FooterWidthDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Footer width</Text>
        <Parameter>
            <Name>FooterWidthDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FooterWidthDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FrontFooterWidthDimensionStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Front footer width</Text>
        <Parameter>
            <Name>FrontFooterWidthDimensionTextStemwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FrontFooterWidthDimensionOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>TopElevationStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Top elevation</Text>
        <Parameter>
            <Name>TopElevationTextStemwallSectionView</Name>
            <Value>TOP OF WINGWALL EL.</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>TopElevationOffsetStemwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BottomElevationStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Bottom elevation</Text>
        <Parameter>
            <Name>BottomElevationTextStemwallSectionView</Name>
            <Value>BOTTOM OF WINGWALL EL.</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>BottomElevationOffsetStemwallSectionView</Name>
          <Value>4572.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>XOffset</Name>
            <Value>X-offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>YOffset</Name>
          <Value>Y-offset</Value>
          <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>KeyedJointStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Keyed construction joint</Text>
        <Parameter>
            <Name>KeyedJointTextStemwallSectionView</Name>
            <Value>KEYED CONSTRUCTION JOINT</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>KeyedJointOffsetStemwallSectionViewX</Name>
          <Value>-2032.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>KeyedJointOffsetStemwallSectionViewY</Name>
          <Value>1016.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ToeStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Toe</Text>
        <Parameter>
            <Name>ToeTextStemwallSectionView</Name>
            <Value>WINGWALL TOE</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>ToeOffsetStemwallSectionViewX</Name>
          <Value>-1270.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>ToeOffsetStemwallSectionViewY</Name>
          <Value>-508.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HeelStemwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Heel</Text>
        <Parameter>
            <Name>HeelTextStemwallSectionView</Name>
            <Value>WINGWALL HEEL</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>HeelOffsetStemwallSectionViewX</Name>
          <Value>1016.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>HeelOffsetStemwallSectionViewY</Name>
          <Value>-762.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>StemWallSectionViewSeparator</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>StemwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>XOffset</Name>
            <Value>X-offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>YOffset</Name>
          <Value>Y-offset</Value>
          <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>WallLShapedOffsetStemwallSectionView</Name>
            <Text>Wall L-shaped bars label position</Text>
            <Value>(1143.0,2032.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>WallLongitudinalOffsetStemwallSectionView</Name>
            <Text>Wall longitudinal bars label position</Text>
            <Value>(889.0,254.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>FooterLongitudinalOffsetStemwallSectionView</Name>
            <Text>Footer longitudinal bars label position</Text>
            <Value>(762.0,-1524.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>CopingStirrupOffsetStemwallSectionView</Name>
            <Text>Coping stirrup bars label position</Text>
            <Value>(762.0,1270.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>CopingLongitudinalOffsetStemwallSectionView</Name>
            <Text>Coping longitudinal bars label position</Text>
            <Value>(1143.0,-508.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderWingwallSectionViewProperties</Name>
      <Text>Wingwall section view</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>PositionRowWingwallSectionView</Name>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>PositionWingwallSectionView</Name>
            <Text>Position</Text>
            <Value>(25400.0,3048.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Offset</Name>
            <Value>Offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LabelWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Label</Text>
        <Parameter>
          <Name>LabelWingwallSectionView</Name>
          <Value>Wingwall Section View</Value>
          <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LabelOffsetWingwallSectionView</Name>
          <Value>1524.</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallHeightDimensionWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall height</Text>
        <Parameter>
            <Name>WallHeightDimensionTextWingwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallHeightDimensionOffsetWingwallSectionView</Name>
          <Value>1219.2</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WallThicknessDimensionWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Wall thickness</Text>
        <Parameter>
            <Name>WallThicknessDimensionTextWingwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>WallThicknessDimensionOffsetWingwallSectionView</Name>
          <Value>-762.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FooterDepthDimensionWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Footer depth</Text>
        <Parameter>
            <Name>FooterDepthDimensionTextWingwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FooterDepthDimensionOffsetWingwallSectionView</Name>
          <Value>-762.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FooterWidthDimensionWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Footer width</Text>
        <Parameter>
            <Name>FooterWidthDimensionTextWingwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FooterWidthDimensionOffsetWingwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>FrontFooterWidthDimensionWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Front footer width</Text>
        <Parameter>
            <Name>FrontFooterWidthDimensionTextWingwallSectionView</Name>
            <Value></Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>FrontFooterWidthDimensionOffsetWingwallSectionView</Name>
          <Value>609.6</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>TopElevationWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Top elevation</Text>
        <Parameter>
            <Name>TopElevationTextWingwallSectionView</Name>
            <Value>TOP OF WINGWALL EL.</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>TopElevationOffsetWingwallSectionView</Name>
          <Value>3810.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>BottomElevationWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Bottom elevation</Text>
        <Parameter>
            <Name>BottomElevationTextWingwallSectionView</Name>
            <Value>BOTTOM OF WINGWALL EL.</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>BottomElevationOffsetWingwallSectionView</Name>
          <Value>3810.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>XOffset</Name>
            <Value>X-offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>YOffset</Name>
          <Value>Y-offset</Value>
          <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>KeyedJointWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Keyed construction joint</Text>
        <Parameter>
            <Name>KeyedJointTextWingwallSectionView</Name>
            <Value>KEYED CONSTRUCTION JOINT</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>KeyedJointOffsetWingwallSectionViewX</Name>
          <Value>-3556.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>KeyedJointOffsetWingwallSectionViewY</Name>
          <Value>1016.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>ToeWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Toe</Text>
        <Parameter>
            <Name>ToeTextWingwallSectionView</Name>
            <Value>WINGWALL TOE</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>ToeOffsetWingwallSectionViewX</Name>
          <Value>1016.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>ToeOffsetWingwallSectionViewY</Name>
          <Value>-762.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>HeelWingwallSectionViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Heel</Text>
        <Parameter>
            <Name>HeelTextWingwallSectionView</Name>
            <Value>WINGWALL HEEL</Value>
            <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>HeelOffsetWingwallSectionViewX</Name>
          <Value>-1270.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
        <Parameter>
          <Name>HeelOffsetWingwallSectionViewY</Name>
          <Value>-508.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>WingwallSectionViewSeparator</Name>
        <ValueType>Separator</ValueType>
      </Parameter>
      <Parameter>
        <Name>WingwallSectionViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>XOffset</Name>
            <Value>X-offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
          <Name>YOffset</Name>
          <Value>Y-offset</Value>
          <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>WallLShapedOffsetWingwallSectionView</Name>
            <Text>Wall L-shaped bars label position</Text>
            <Value>(1143.0,2667.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>WallLongitudinalOffsetWingwallSectionView</Name>
            <Text>Wall longitudinal bars label position</Text>
            <Value>(889.0,254.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>CopingStirrupOffsetWingwallSectionView</Name>
            <Text>Coping stirrup bars label position</Text>
            <Value>(762.0,-508.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>CopingLongitudinalOffsetWingwallSectionView</Name>
            <Text>Coping longitudinal bars label position</Text>
            <Value>(762.0,1651.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
    <Parameter>
      <Name>ExpanderIsometricViewProperties</Name>
      <Text>Isometric view</Text>
      <Value>False</Value>
      <ValueType>Expander</ValueType>
      <Parameter>
        <Name>PositionRowIsometricView</Name>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>PositionIsometricView</Name>
            <Text>Position</Text>
            <Value>(10160.0,-7620.0)</Value>
            <ValueType>Point2D</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>IsometricViewParamsTextRow</Name>
        <Text> </Text>
        <ValueType>Row</ValueType>
        <Parameter>
            <Name>Text</Name>
            <Value>Text</Value>
            <ValueType>Text</ValueType>
        </Parameter>
        <Parameter>
            <Name>Offset</Name>
            <Value>Offset</Value>
            <ValueType>Text</ValueType>
        </Parameter>
      </Parameter>
      <Parameter>
        <Name>LabelIsometricViewRow</Name>
        <ValueType>Row</ValueType>
        <Text>Label</Text>
        <Parameter>
          <Name>LabelIsometricView</Name>
          <Value>Isometric View</Value>
          <ValueType>String</ValueType>
        </Parameter>
        <Parameter>
          <Name>LabelOffsetIsometricView</Name>
          <Value>-254.0</Value>
          <ValueType>Length</ValueType>
        </Parameter>
      </Parameter>
    </Parameter>
  </Page>
</Element>