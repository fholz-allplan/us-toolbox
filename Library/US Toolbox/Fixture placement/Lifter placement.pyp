<?xml version='1.0' encoding='UTF-8'?>
<Element xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2026/schemas/PythonPart.xsd">
	<Script>
		<Name>USToolbox\Fixtures\Lifters.py</Name>
		<Title>Lifter placement</Title>
		<Version>1.0</Version>
		<ReadLastInput>False</ReadLastInput>
	</Script>
	<Page>
		<Name>Page1</Name>
		<Text>Lifter placement</Text>
		
		<Parameter>
			<Name>LibraryDialogsExpander</Name>
			<Text>Library dialogs</Text>
			<ValueType>Expander</ValueType>
			<Parameters>
			
				<Parameter>
					<Name>CreateAsPP</Name>
					<Text>Create as PythonPart</Text>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				
				<Parameter>
					<Name>IsCrosshair</Name>
					<Text>Crosshair</Text>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				
				<Parameter>
					<Name>LibraryElementType</Name>
					<Text>Type of library element</Text>
					<Value>Fixture</Value>
					<ValueType>RadioButtonGroup</ValueType>
					<Parameters>
						<Parameter>
							<Name>SmartSymbolRadioButton</Name>
							<Text>Smart symbol</Text>
							<Value>SmartSymbol</Value>
							<ValueType>RadioButton</ValueType>
						</Parameter>
						<Parameter>
							<Name>FixtureRadioButton</Name>
							<Text>Fixture</Text>
							<Value>Fixture</Value>
							<ValueType>RadioButton</ValueType>
						</Parameter>
					</Parameters>
				</Parameter>
				<Parameter>
					<Name>SmartSymbolPath</Name>
					<Text>Select smart symbol</Text>
					<Value/>
					<ValueType>String</ValueType>
					<ValueDialog>SmartSymbolDialog</ValueDialog>
					<Visible>LibraryElementType == "SmartSymbol"</Visible>
				</Parameter>
				<Parameter>
					<Name>FixturePath</Name>
					<Text>Select fixture</Text>
					<Value/>
					<ValueType>String</ValueType>
					<ValueDialog>FixtureDialog</ValueDialog>
					<Visible>LibraryElementType == "Fixture"</Visible>
				</Parameter>
			
				<Parameter>
					<Name>Rotation</Name>
					<Text>Rotation</Text>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
				</Parameter>
				<Parameter>
					<Name>RotationY</Name>
					<Text>Rotation in Y</Text>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
				</Parameter>
				<Parameter>
					<Name>CentralOrientation</Name>
					<Text>Central orientation</Text>
					<Value>False</Value>
					<ValueType>CheckBox</ValueType>
				</Parameter>
				<Parameter>
					<Name>Orientation</Name>
					<Text>Orientation</Text>
					<Value>0</Value>
					<ValueType>Angle</ValueType>
				</Parameter>
				<Parameter>
					<Name>xOffset</Name>
					<Text>X offset</Text>
					<Value>1219.2</Value>
					<ValueType>Length</ValueType>
				</Parameter>
				<Parameter>
					<Name>yOffset</Name>
					<Text>Y offset</Text>
					<Value>1219.2</Value>
					<ValueType>Length</ValueType>
				</Parameter>			
			</Parameters>			
		</Parameter>
	</Page>
</Element>