<?xml version="1.0" encoding="utf-8"?>
<Element
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:noNamespaceSchemaLocation="https://pythonparts.allplan.com/2027/schemas/PythonPart.xsd">

    <Script>
        <Name>USToolbox\marking\HardwareAssociation.py</Name>
        <Title>Hardware association</Title>
        <Version>1.0</Version>
        <ReadLastInput>True</ReadLastInput>
    </Script>

    <Page>
        <Name>MainPage</Name>
        <Text>Main page</Text>
        <Parameters>
            <Parameter>
                <Name>SelectionExpander</Name>
                <Text>Selection</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>SelectedCount</Name>
                    <Text>Selected elements</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>NewSelectionButton</Name>
                    <Text>Select elements</Text>
                    <ValueType>Row</ValueType>
                    <Parameter>
                        <Name>NewSelectionButton</Name>
                        <Text>New selection</Text>
                        <EventId>1002</EventId>
                        <ValueType>Button</ValueType>
                    </Parameter>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>ExecuteExpander</Name>
                <Text>Execute</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>RunButton</Name>
                    <Text>Confirm attributes and filters</Text>
                    <ValueType>Row</ValueType>
                    <Parameter>
                        <Name>RunButton</Name>
                        <Text>Run</Text>
                        <EventId>1001</EventId>
                        <ValueType>Button</ValueType>
                    </Parameter>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>AttributeExpander</Name>
                <Text>Attribute selection</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>ReadAttribute</Name>
                    <Text>Object (read)</Text>
                    <Value>507</Value>
                    <ValueType>Integer</ValueType>
                </Parameter>
                <Parameter>
                    <Name>WriteAttribute</Name>
                    <Text>Hardware (write)</Text>
                    <Value>419</Value>
                    <ValueType>Integer</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>OptionsExpander</Name>
                <Text>Options</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>AvoidRecheck</Name>
                    <Text>Avoid reinforcement re-check</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ExtraIntersectionCheck</Name>
                    <Text>Extra intersection check</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ShellThickness</Name>
                    <Text>Shell thickness</Text>
                    <Value>6.35</Value>
                    <ValueType>Length</ValueType>
                </Parameter>
                <Parameter>
                    <Name>DoubleSidedShell</Name>
                    <Text>Double sided shell</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>PreferredNamePrefix</Name>
                    <Text>Preferred name prefix</Text>
                    <Value>F</Value>
                    <ValueType>String</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>ResultsExpander</Name>
                <Text>Results</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>ObjectsFound</Name>
                    <Text>Objects found</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>BarsFound</Name>
                    <Text>Bars found</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>FixturesFound</Name>
                    <Text>Fixtures found</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>BarCollisionsFound</Name>
                    <Text>Bar collisions found</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>FixtureCollisionsFound</Name>
                    <Text>Fixture collisions found</Text>
                    <Value>0</Value>
                    <ValueType>Integer</ValueType>
                    <Enable>False</Enable>
                </Parameter>
                <Parameter>
                    <Name>BadObjectsFound</Name>
                    <Text>Bad objects found</Text>
                    <Value></Value>
                    <ValueType>String</ValueType>
                    <Enable>False</Enable>
                </Parameter>
            </Parameter>
        </Parameters>
    </Page>

    <Page>
        <Name>ObjectFilter</Name>
        <Text>Object filter</Text>
        <Parameters>
            <Parameter>
                <Name>ArchExpander</Name>
                <Text>Architectural objects</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>ArchChimney</Name>
                    <Text>Chimney</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchColumn</Name>
                    <Text>Column</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchBeam</Name>
                    <Text>Downstand Beam, Upstand Beam</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchFlushPier</Name>
                    <Text>Flush pier</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchPlumbing</Name>
                    <Text>Plumbing Component</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchPolyPlumbing</Name>
                    <Text>Polygonal plumbing component</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchSlab</Name>
                    <Text>Slab layer</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchUpstandCircular</Name>
                    <Text>Upstand, circular</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchUpstandEntity</Name>
                    <Text>Upstand, entity-based</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchUpstandPolygonal</Name>
                    <Text>Upstand, polygonal</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchUpstandStraight</Name>
                    <Text>Upstand, straight</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchWallCircular</Name>
                    <Text>Wall, circular</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchWallEntity</Name>
                    <Text>Wall, entity-based</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchWallPolygonal</Name>
                    <Text>Wall, polygonal</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchWallProfiled</Name>
                    <Text>Wall, profiled</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>ArchWallStraight</Name>
                    <Text>Wall, straight</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>Obj3DExpander</Name>
                <Text>3D objects</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>Obj3DCircle</Name>
                    <Text>3D Circle</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DLine</Name>
                    <Text>3D Line</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DPolyline</Name>
                    <Text>3D Polyline</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DSpline</Name>
                    <Text>3D Spline</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DSurface</Name>
                    <Text>3D Surface</Text>
                    <Value>False</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DObject</Name>
                    <Text>3D object</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DCustomComponent</Name>
                    <Text>Custom Component</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DCylinder</Name>
                    <Text>Cylinder</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DGeneralCurve</Name>
                    <Text>General 3D Curve</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DGeneralObject</Name>
                    <Text>General 3D Object</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DGeneralSurface</Name>
                    <Text>General 3D Surface</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DOffsetPolyline</Name>
                    <Text>Offset 3D Polyline - Line</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
                <Parameter>
                    <Name>Obj3DSphere</Name>
                    <Text>Sphere</Text>
                    <Value>True</Value>
                    <ValueType>CheckBox</ValueType>
                </Parameter>
            </Parameter>
            <Parameter>
                <Name>AdditionalExpander</Name>
                <Text>Additional objects</Text>
                <ValueType>Expander</ValueType>
                <Parameter>
                    <Name>AdditionalObjects</Name>
                    <Text>Object types (; separated)</Text>
                    <Value>Strip Foundation;Block Foundation;Slab Foundation</Value>
                    <ValueType>String</ValueType>
                </Parameter>
            </Parameter>
        </Parameters>
    </Page>
</Element>
